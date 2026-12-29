#!/usr/bin/env python3
"""
Colab Local LLM Article Translation Auditor (Ollama: Qwen2.5 / Qwen3 / GLM-4)
=============================================================================
Tự động `git clone` / `git pull` dữ liệu bài viết từ repo:
    https://github.com/Duy-Thong/Audit-website-language
(chỉ sparse-checkout `data/articles/by-slug/` để pull cực nhanh), sau đó dùng
LLM local chạy trên GPU Google Colab (qua Ollama: `qwen2.5:7b`, `qwen2.5:14b`,
`qwen3:8b`, `glm4:9b`...) để đối chiếu từng bài viết giữa bản gốc `vi` và
7 ngôn ngữ (`en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`).

Với mỗi bài viết, script xuất ra **1 file Markdown báo cáo riêng** dạng bảng
trong folder riêng theo thời gian chạy (giờ VN UTC+7):
`audit-reports/ollama_YYYYMMDD_HHMMSS/<slug>.md` kèm `INDEX.md`, và **tự động commit & push
trực tiếp lên GitHub** bằng `GITHUB_TOKEN` (không cần Google Drive).

-----------------------------------------------------------------------------
CÁCH 1 — CHẠY TRÊN GOOGLE COLAB GPU (T4 / L4 / A100, hoạt động cả khi repo Private)
-----------------------------------------------------------------------------
1. Bật GPU: Runtime -> Change runtime type -> T4 / L4 / A100 GPU.
2. Bật secret `GITHUB_TOKEN` ở biểu tượng chìa khóa (Colab Secrets) bên trái.
3. Cell 1 (cài & bật Ollama 1 lần):
     !curl -fsSL https://ollama.com/install.sh | sh
     !pip -q install requests
     import subprocess, time
     subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
     time.sleep(3)
4. Cell 2: dán trực tiếp toàn bộ nội dung file này vào cell rồi bấm ▶ Run
   (hoặc upload file lên Colab rồi chạy `!python3 colab_llm_audit_articles.py`).

-----------------------------------------------------------------------------
CÁCH 2 — CHẠY LOCAL / TERMINAL CLI
-----------------------------------------------------------------------------
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles.py --scope all --model auto --push-every 5

# Chạy tiếp vào đúng subfolder gần nhất nếu bị tạm dừng:
python3 scripts/colab_llm_audit_articles.py --run-id latest
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

import requests

REPO_URL = "https://github.com/Duy-Thong/Audit-website-language.git"
BASE_SITE_URL = "https://v3-deepculture.vercel.app"
SOURCE_LOCALE = "vi"
DEFAULT_REPORTS_ROOT = "audit-reports"
RUN_PREFIX = "ollama"
VN_TZ = timezone(timedelta(hours=7))

LOCALE_NAMES: dict[str, str] = {
    "vi": "Tiếng Việt",
    "en": "English",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "zh": "Chinese Simplified (中文)",
    "fr": "French (Français)",
    "de": "German (Deutsch)",
    "es": "Spanish (Español)",
}

DEFAULT_TARGET_LOCALES = ["en", "ja", "ko", "zh", "fr", "de", "es"]

SEVERITY_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "OK": 4}
SEVERITY_BADGE = {
    "CRITICAL": "🔴 CRITICAL",
    "HIGH": "🟠 HIGH",
    "MEDIUM": "🟡 MEDIUM",
    "LOW": "🔵 LOW",
    "OK": "🟢 OK",
}

# Dấu tiếng Việt đặc trưng để phát hiện nhanh đoạn văn bị fallback chưa dịch
VI_STRICT_RE = re.compile(
    r"[ăĂđĐơƠưƯảãạấầẩẫậắằẳẵặẻẽẹếềểễệỉĩịỏõọốồổỗộớờởỡợủũụứừửữựỷỹỵ"
    r"ẢÃẠẤẦẨẪẬẮẰẲẴẶẺẼẸẾỀỂỄỆỈĨỊỎÕỌỐỒỔỖỘỚỜỞỠỢỦŨỤỨỪỬỮỰỶỸỴ]"
)

OLLAMA_RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "issues": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "field": {"type": "string"},
                    "vi_text": {"type": "string"},
                    "target_text": {"type": "string"},
                    "severity": {
                        "type": "string",
                        "enum": ["CRITICAL", "HIGH", "MEDIUM", "LOW"],
                    },
                    "error_type": {
                        "type": "string",
                        "enum": [
                            "untranslated",
                            "missing_content",
                            "mistranslated",
                            "cultural_term_error",
                            "unnatural_phrasing",
                            "truncated_or_broken",
                        ],
                    },
                    "reason": {"type": "string"},
                    "suggestion": {"type": "string"},
                },
                "required": [
                    "field",
                    "vi_text",
                    "target_text",
                    "severity",
                    "error_type",
                    "reason",
                    "suggestion",
                ],
            },
        },
        "overall_note": {"type": "string"},
    },
    "required": ["issues", "overall_note"],
}


def now_vn() -> datetime:
    return datetime.now(VN_TZ)


def _get_colab_secret(name: str) -> str:
    try:
        from google.colab import userdata  # type: ignore
        val = userdata.get(name)
        return val.strip() if isinstance(val, str) else ""
    except Exception:
        return ""


def resolve_github_token(cli_token: str = "") -> str:
    for val in (
        cli_token,
        os.environ.get("GITHUB_TOKEN", ""),
        os.environ.get("GH_TOKEN", ""),
        _get_colab_secret("GITHUB_TOKEN"),
        _get_colab_secret("GH_TOKEN"),
    ):
        if val and val.strip():
            return val.strip()
    return ""


def build_github_auth_url(repo_url: str, github_token: str) -> str:
    """Chèn GitHub PAT vào HTTPS URL bằng x-access-token."""
    if not github_token:
        return repo_url
    parsed = urlsplit(repo_url)
    if parsed.scheme not in ("http", "https"):
        return repo_url
    host = parsed.netloc.split("@")[-1]
    encoded_token = quote(github_token, safe="")
    return urlunsplit((parsed.scheme, f"x-access-token:{encoded_token}@{host}", parsed.path, parsed.query, parsed.fragment))


def redact_secrets(text: str, secrets: list[str] | None) -> str:
    if not text or not secrets:
        return text
    masked = text
    for sec in secrets:
        if not sec:
            continue
        masked = masked.replace(sec, "***")
        enc = quote(sec, safe="")
        if enc and enc != sec:
            masked = masked.replace(enc, "***")
    return masked


def run_cmd(
    cmd: list[str],
    cwd: Path | None = None,
    secrets: list[str] | None = None,
    check: bool = True,
    capture: bool = False,
) -> subprocess.CompletedProcess[str]:
    safe_cmd = redact_secrets(" ".join(cmd), secrets)
    print(f"$ {safe_cmd}")
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    proc = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        text=True,
        capture_output=capture,
        check=False,
    )
    if check and proc.returncode != 0:
        err_detail = redact_secrets((proc.stderr or proc.stdout or "").strip(), secrets)
        raise RuntimeError(f"Lệnh thất bại (exit={proc.returncode}): {safe_cmd}\n{err_detail}")
    return proc


def sync_repo(
    repo_dir: Path,
    repo_url: str,
    branch: str,
    reports_root: str = DEFAULT_REPORTS_ROOT,
    github_token: str = "",
    sparse: bool = True,
) -> Path:
    """Clone hoặc pull bản mới nhất từ GitHub (sparse-checkout i18n, functional, articles và reports_root)."""
    auth_url = build_github_auth_url(repo_url, github_token)
    secrets = [github_token] if github_token else []
    clean_root = reports_root.strip("/")
    sparse_dirs = ["data/i18n", "data/functional/by-slug", "data/articles/by-slug"]
    if clean_root:
        sparse_dirs.append(clean_root)

    if not (repo_dir / ".git").exists():
        repo_dir.parent.mkdir(parents=True, exist_ok=True)
        if sparse:
            run_cmd(
                [
                    "git",
                    "clone",
                    "--depth",
                    "1",
                    "--branch",
                    branch,
                    "--filter=blob:none",
                    "--sparse",
                    auth_url,
                    str(repo_dir),
                ],
                secrets=secrets,
            )
            run_cmd(["git", "sparse-checkout", "set", *sparse_dirs], cwd=repo_dir)
        else:
            run_cmd(["git", "clone", "--depth", "1", "--branch", branch, auth_url, str(repo_dir)], secrets=secrets)
        # Xóa token khỏi .git/config để không lưu plaintext trên đĩa
        run_cmd(["git", "remote", "set-url", "origin", repo_url], cwd=repo_dir)
    else:
        if sparse:
            run_cmd(["git", "sparse-checkout", "add", *sparse_dirs], cwd=repo_dir, check=False, capture=True)
        run_cmd(["git", "pull", "--rebase", auth_url, branch], cwd=repo_dir, secrets=secrets)

    if not (repo_dir / "data").exists():
        raise FileNotFoundError(f"Không tìm thấy thư mục {repo_dir / 'data'} sau khi pull repo.")
    return repo_dir


def resolve_run_output_dir(
    repo_dir: Path,
    reports_root: str,
    run_id: str,
    prefix: str = RUN_PREFIX,
) -> tuple[Path, str]:
    """Dùng lại subfolder lần đầu chạy (mặc định 'latest'); chỉ tạo subfolder mới khi chưa có hoặc run_id='new'."""
    root_dir = repo_dir / reports_root.strip("/")
    rid = run_id.strip()
    if not rid or rid.lower() in ("latest", "auto"):
        if root_dir.exists():
            candidates = sorted(
                p.name for p in root_dir.iterdir() if p.is_dir() and p.name.startswith(f"{prefix}_")
            )
            if candidates:
                chosen = candidates[-1]
                return root_dir / chosen, chosen
        rid = f"{prefix}_{now_vn().strftime('%Y%m%d_%H%M%S')}"
        return root_dir / rid, rid
    if rid.lower() == "new":
        rid = f"{prefix}_{now_vn().strftime('%Y%m%d_%H%M%S')}"
    return root_dir / rid, rid


def git_commit_and_push(
    repo_dir: Path,
    output_dir: Path,
    repo_url: str,
    branch: str,
    github_token: str,
    message: str,
    git_user_name: str,
    git_user_email: str,
) -> bool:
    """Commit toàn bộ báo cáo trong output_dir và push thẳng lên GitHub."""
    if not (repo_dir / ".git").exists():
        print("  ! Bỏ qua git push: không tìm thấy .git trong --repo-dir.")
        return False

    try:
        rel_out = output_dir.resolve().relative_to(repo_dir.resolve())
    except ValueError:
        print(
            f"  ! Bỏ qua git push: thư mục báo cáo ({output_dir.resolve()}) "
            f"phải nằm bên trong --repo-dir ({repo_dir.resolve()})."
        )
        return False

    secrets = [github_token] if github_token else []
    auth_url = build_github_auth_url(repo_url, github_token)

    run_cmd(["git", "config", "user.name", git_user_name], cwd=repo_dir, capture=True)
    run_cmd(["git", "config", "user.email", git_user_email], cwd=repo_dir, capture=True)
    run_cmd(["git", "add", "-A", "--", str(rel_out)], cwd=repo_dir, capture=True)

    diff_check = run_cmd(
        ["git", "diff", "--cached", "--quiet", "--", str(rel_out)],
        cwd=repo_dir,
        check=False,
        capture=True,
    )
    if diff_check.returncode == 0:
        return False

    run_cmd(["git", "commit", "-m", message], cwd=repo_dir, capture=True)

    push_proc = run_cmd(
        ["git", "push", auth_url, f"HEAD:{branch}"],
        cwd=repo_dir,
        secrets=secrets,
        check=False,
        capture=True,
    )
    if push_proc.returncode != 0:
        print("  ! Push bị từ chối (remote có commit mới), đang pull --rebase rồi push lại...")
        run_cmd(["git", "pull", "--rebase", auth_url, branch], cwd=repo_dir, secrets=secrets, capture=True)
        run_cmd(["git", "push", auth_url, f"HEAD:{branch}"], cwd=repo_dir, secrets=secrets, capture=True)

    print(f"  ✓ Đã commit & push lên nhánh `{branch}`: {message}")
    return True


def pick_best_model() -> str:
    """
    Chọn model đa ngôn ngữ tốt nhất vừa VRAM GPU (bản quantize Q4_K_M mặc định của Ollama).

    Qwen2.5 được chọn vì: hỗ trợ chính thức 29+ ngôn ngữ gồm đủ vi/en/ja/ko/zh/fr/de/es,
    mạnh nhất nhóm open-weight ở CJK, bám JSON schema ổn định, không có "thinking" làm chậm.
    - >= 40GB (A100/H100): qwen2.5:32b (~20GB) — chất lượng gần GPT-4o-mini cho QA dịch.
    - >= 14GB (T4 15GB, L4 24GB): qwen2.5:14b (~9GB) — cân bằng tốt nhất cho Colab.
    - < 14GB / không có GPU: qwen2.5:7b (~4.7GB).
    """
    vram_mb = 0
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        vram_mb = max(int(x.strip()) for x in out.splitlines() if x.strip())
    except Exception:
        pass

    if vram_mb >= 40000:
        model = "qwen2.5:32b"
    elif vram_mb >= 14000:
        model = "qwen2.5:14b"
    else:
        model = "qwen2.5:7b"
    print(f"GPU VRAM phát hiện: {vram_mb} MB -> tự chọn model `{model}`")
    return model


def check_ollama_ready(ollama_url: str, model: str) -> None:
    """Kiểm tra server Ollama đang chạy và đã pull model chưa."""
    try:
        r = requests.get(f"{ollama_url.rstrip('/')}/api/tags", timeout=10)
        r.raise_for_status()
    except Exception as exc:
        raise RuntimeError(
            f"Không kết nối được Ollama tại {ollama_url}. "
            f"Hãy chạy `ollama serve &` trước. Chi tiết: {exc}"
        ) from exc

    models = [m.get("name", "") for m in r.json().get("models", [])]
    if not any(m == model or m.startswith(f"{model}:") for m in models):
        print(f"Model '{model}' chưa có sẵn trong Ollama, đang tự động pull...")
        run_cmd(["ollama", "pull", model])


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def is_noop_suggestion(target_text: str, suggestion: str) -> bool:
    """Trả về True nếu gợi ý sửa giống hệt bản gốc (lỗi ảo)."""
    tgt = normalize_text(target_text).strip("`\"'")
    sug = normalize_text(suggestion).strip("`\"'")
    if not tgt or not sug:
        return False
    if tgt.startswith("(Thiếu "):
        return False
    return tgt == sug


def escape_md_cell(text: str, max_len: int = 260) -> str:
    s = normalize_text(text)
    if len(s) > max_len:
        s = s[: max_len - 1] + "…"
    return s.replace("|", "\\|").replace("\n", " ")


def detect_fast_rule_issues(
    vi_art: dict[str, Any],
    tgt_art: dict[str, Any],
    locale: str,
) -> tuple[list[dict[str, str]], bool]:
    """
    Kiểm tra nhanh lỗi cứng trước khi gọi LLM.
    Trả về (danh_sách_lỗi, skip_llm):
    - Nếu trang thiếu/redirect hoặc toàn bộ blocks đều chưa dịch (y hệt VI) -> skip_llm = True để tiết kiệm GPU.
    """
    issues: list[dict[str, str]] = []
    status = tgt_art.get("status", "missing")
    if status != "ok":
        issues.append(
            {
                "field": "page_status",
                "vi_text": f"status={vi_art.get('status', 'ok')}",
                "target_text": f"status={status}",
                "severity": "CRITICAL",
                "error_type": "missing_content",
                "reason": f"Trang ngôn ngữ {locale.upper()} không khả dụng (status={status}).",
                "suggestion": "Kiểm tra lại route/build bản dịch của bài viết này.",
            }
        )
        return issues, True

    vi_blocks = [normalize_text(b) for b in vi_art.get("blocks", []) if normalize_text(b)]
    tgt_blocks = [normalize_text(b) for b in tgt_art.get("blocks", []) if normalize_text(b)]

    if vi_blocks and not tgt_blocks:
        issues.append(
            {
                "field": "blocks",
                "vi_text": f"{len(vi_blocks)} đoạn nội dung",
                "target_text": "(Trống)",
                "severity": "CRITICAL",
                "error_type": "missing_content",
                "reason": "Nội dung chính của bài viết bị trống hoàn toàn.",
                "suggestion": "Bổ sung bản dịch nội dung bài viết.",
            }
        )
        return issues, True

    # Kiểm tra xem có phải toàn bộ bài viết đang fallback nguyên văn tiếng Việt không
    vi_set = set(vi_blocks)
    long_tgt = [b for b in tgt_blocks if len(b) >= 25]
    same_as_vi = [b for b in long_tgt if b in vi_set]
    vi_diacritic_blocks = [b for b in long_tgt if len(VI_STRICT_RE.findall(b)) >= 3]

    if long_tgt and (len(same_as_vi) / len(long_tgt) >= 0.7 or len(vi_diacritic_blocks) / len(long_tgt) >= 0.7):
        sample_vi = vi_blocks[0] if vi_blocks else ""
        sample_tgt = same_as_vi[0] if same_as_vi else vi_diacritic_blocks[0]
        issues.append(
            {
                "field": "full_article",
                "vi_text": sample_vi,
                "target_text": sample_tgt,
                "severity": "CRITICAL",
                "error_type": "untranslated",
                "reason": (
                    f"Toàn bộ hoặc phần lớn bài viết ({len(same_as_vi)}/{len(long_tgt)} đoạn dài) "
                    f"vẫn đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch {locale.upper()})."
                ),
                "suggestion": f"Cần dịch toàn bộ nội dung bài viết sang {LOCALE_NAMES.get(locale, locale)}.",
            }
        )
        return issues, True

    return issues, False


def build_llm_chunks(
    vi_art: dict[str, Any],
    tgt_art: dict[str, Any],
    max_blocks: int,
    max_chars_per_block: int,
    chunk_size: int,
    overlap: int = 2,
) -> list[dict[str, Any]]:
    """
    Tạo các chunk gửi LLM, chống lệch index giữa bản VI và bản dịch.

    - Metadata (title/description/h1) luôn ghép cặp 1-1 trong chunk đầu tiên.
    - Nếu số đoạn VI == số đoạn bản dịch: ghép cặp 1-1 theo thứ tự (mode="pairs").
    - Nếu số đoạn khác nhau (thực tế nhiều bài lệch ±1 do caption ảnh, breadcrumb...):
      KHÔNG ép 1-1 theo index (sẽ làm lệch dây chuyền toàn bộ đoạn phía sau), mà gửi
      2 danh sách đoạn VI và đoạn dịch tương ứng theo tỷ lệ vị trí, có chồng lấn
      `overlap` đoạn ở 2 đầu, để LLM tự căn theo ngữ nghĩa (mode="segments").
    """
    chunks: list[dict[str, Any]] = []

    meta_pairs: list[dict[str, str]] = []
    for field in ("title", "description", "h1"):
        v = normalize_text(vi_art.get(field, ""))
        t = normalize_text(tgt_art.get(field, ""))
        if v or t:
            meta_pairs.append({"field": field, "vi": v[:max_chars_per_block], "target": t[:max_chars_per_block]})
    if meta_pairs:
        chunks.append({"mode": "pairs", "pairs": meta_pairs})

    vi_blocks = [normalize_text(b) for b in vi_art.get("blocks", []) if normalize_text(b)]
    tgt_blocks = [normalize_text(b) for b in tgt_art.get("blocks", []) if normalize_text(b)]
    if max_blocks > 0 and len(vi_blocks) > max_blocks:
        keep_tgt = round(max_blocks * len(tgt_blocks) / len(vi_blocks))
        vi_blocks = vi_blocks[:max_blocks]
        tgt_blocks = tgt_blocks[:keep_tgt]

    def cut(s: str) -> str:
        return s[:max_chars_per_block]

    if len(vi_blocks) == len(tgt_blocks):
        for start in range(0, len(vi_blocks), chunk_size):
            pairs = [
                {"field": f"block[{i + 1}]", "vi": cut(vi_blocks[i]), "target": cut(tgt_blocks[i])}
                for i in range(start, min(start + chunk_size, len(vi_blocks)))
            ]
            chunks.append({"mode": "pairs", "pairs": pairs})
        return chunks

    n_vi, n_tgt = len(vi_blocks), len(tgt_blocks)
    ratio = n_tgt / max(n_vi, 1)
    for start in range(0, n_vi, chunk_size):
        end = min(start + chunk_size, n_vi)
        t_start = max(0, int(start * ratio) - overlap)
        t_end = min(n_tgt, int(round(end * ratio)) + overlap)
        chunks.append(
            {
                "mode": "segments",
                "vi_segment": [{"field": f"vi_block[{i + 1}]", "text": cut(vi_blocks[i])} for i in range(start, end)],
                "target_segment": [
                    {"field": f"target_block[{j + 1}]", "text": cut(tgt_blocks[j])} for j in range(t_start, t_end)
                ],
                "is_first": start == 0,
                "is_last": end == n_vi,
            }
        )
    return chunks


def call_ollama_audit(
    ollama_url: str,
    model: str,
    route: str,
    locale: str,
    chunk: dict[str, Any],
    num_ctx: int = 8192,
    timeout: int = 600,
) -> dict[str, Any]:
    """Gọi Ollama local LLM trả về danh sách lỗi chuẩn JSON schema."""
    lang_label = LOCALE_NAMES.get(locale, locale)
    system_prompt = (
        "Bạn là chuyên gia QA bản địa hóa (Localization QA) cho website di sản văn hóa Việt Nam "
        "(Deep Culture - PTIT). Nhiệm vụ của bạn là đối chiếu bản gốc Tiếng Việt (vi) với bản dịch "
        f"sang {lang_label} ({locale}) cho từng đoạn trong bài viết và CHỈ báo cáo những đoạn CÓ LỖI.\n\n"
        "Quy tắc chấm mức độ sai (severity):\n"
        "- CRITICAL: Chưa dịch / còn sót nguyên câu tiếng Việt, thiếu nội dung quan trọng, hoặc dịch sai hoàn toàn ý nghĩa lịch sử/văn hóa.\n"
        "- HIGH: Dịch sai nghĩa rõ rệt, sai thuật ngữ di sản/tôn giáo/triều đại Việt Nam, hoặc sai tên địa danh gây hiểu nhầm.\n"
        "- MEDIUM: Đúng ý chính nhưng diễn đạt gượng gạo kiểu dịch máy, câu cụt/vỡ ngữ pháp, hoặc lặp từ bất thường.\n"
        "- LOW: Lỗi nhỏ về sắc thái, viết hoa, dấu câu, hoặc cách gọi tên riêng chưa đồng nhất.\n\n"
        "Lưu ý quan trọng:\n"
        "- Tên riêng địa danh/di tích Việt Nam giữ nguyên tiếng Việt (có thể kèm phiên âm/dịch nghĩa) là CHẤP NHẬN ĐƯỢC, không tính là chưa dịch.\n"
        "- Nếu một cặp dịch ĐÃ KHỚP và TỰ NHIÊN, KHÔNG đưa vào mảng `issues`.\n"
        "- Nếu toàn bộ bài dịch tốt, trả về `issues: []`.\n"
        "- `vi_text` và `target_text` phải trích NGUYÊN VĂN từ dữ liệu đầu vào; `field` ghi đúng nhãn field tương ứng.\n"
        "- Trường `reason` viết bằng Tiếng Việt ngắn gọn (<= 30 từ). Trường `suggestion` là câu dịch đề xuất bằng "
        f"{lang_label}.\n"
        "- Trả về đúng JSON hợp lệ theo schema."
    )
    if route.startswith("i18n:"):
        system_prompt += (
            "\n\nQuy tắc riêng cho UI i18n:\n"
            "- Key dạng `*Prefix`, `*Suffix`, `*Template` là mảnh ghép câu để nối chuỗi khi render; KHÔNG báo lỗi câu bị cụt hay dư giới từ cuối.\n"
            "- Hậu tố `(VI)` trên tab media (vd: `Podcast (VI)`) là chủ ý UX báo nội dung gốc tiếng Việt; KHÔNG đề xuất xóa `(VI)`.\n"
            "- Định dạng `100 %` ở FR/DE/ES là hợp lệ; KHÔNG báo lỗi nếu `suggestion` giống hệt `target_text`.\n"
            "- Chỉ chấm `CRITICAL` khi sót tiếng Việt, thiếu key, hoặc mất/hỏng placeholder `{...}`."
        )

    if chunk.get("mode") == "segments":
        edge_note = []
        if not chunk.get("is_first"):
            edge_note.append("đầu")
        if not chunk.get("is_last"):
            edge_note.append("cuối")
        user_prompt = (
            f"Route bài viết: {route}\n"
            f"Ngôn ngữ cần kiểm tra: {locale} ({lang_label})\n\n"
            "CHÚ Ý: Số đoạn của bản VI và bản dịch KHÔNG bằng nhau, nên hai danh sách dưới đây KHÔNG "
            "tương ứng 1-1 theo thứ tự. Hãy tự căn từng đoạn VI với đoạn dịch có CÙNG NGHĨA rồi mới đánh giá. "
            "Một đoạn VI có thể tương ứng với 0, 1 hoặc nhiều đoạn dịch (và ngược lại). "
            "Đoạn dịch thừa không có trong VI (vd caption ảnh) thì bỏ qua.\n"
            + (
                f"Đoạn dịch ở phần {' và '.join(edge_note)} danh sách là phần chồng lấn với chunk khác; "
                "KHÔNG báo `missing_content` cho các đoạn VI ở sát mép đó nếu không thấy bản dịch.\n"
                if edge_note
                else ""
            )
            + "Chỉ báo `missing_content` khi chắc chắn một đoạn VI ở giữa danh sách hoàn toàn không có bản dịch.\n\n"
            f"Danh sách đoạn Tiếng Việt (JSON):\n{json.dumps(chunk['vi_segment'], ensure_ascii=False)}\n\n"
            f"Danh sách đoạn {lang_label} (JSON):\n{json.dumps(chunk['target_segment'], ensure_ascii=False)}"
        )
    else:
        user_prompt = (
            f"Route bài viết: {route}\n"
            f"Ngôn ngữ cần kiểm tra: {locale} ({lang_label})\n"
            f"Các cặp nội dung đã căn 1-1 (JSON):\n"
            f"{json.dumps(chunk['pairs'], ensure_ascii=False)}"
        )

    payload: dict[str, Any] = {
        "model": model,
        "stream": False,
        "format": OLLAMA_RESPONSE_SCHEMA,
        "options": {
            "temperature": 0.1,
            "num_ctx": num_ctx,
        },
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    if model.startswith("qwen3"):
        # Tắt chế độ thinking của Qwen3 để output JSON gọn, nhanh hơn
        payload["think"] = False

    for attempt in range(1, 4):
        try:
            resp = requests.post(
                f"{ollama_url.rstrip('/')}/api/chat",
                json=payload,
                timeout=timeout,
            )
            resp.raise_for_status()
            content = resp.json()["message"]["content"]
            parsed = json.loads(content)
            if isinstance(parsed, dict) and "issues" in parsed:
                return parsed
        except Exception as exc:
            if attempt == 3:
                return {
                    "issues": [
                        {
                            "field": "llm_error",
                            "vi_text": "",
                            "target_text": "",
                            "severity": "LOW",
                            "error_type": "truncated_or_broken",
                            "reason": f"Lỗi khi gọi model {model}: {exc}",
                            "suggestion": "Chạy lại bài viết này với --force.",
                        }
                    ],
                    "overall_note": f"LLM call failed: {exc}",
                }
            time.sleep(attempt * 2)

    return {"issues": [], "overall_note": ""}


def audit_single_article(
    article_data: dict[str, Any],
    target_locales: list[str],
    ollama_url: str,
    model: str,
    max_blocks: int,
    max_chars_per_block: int,
    chunk_size: int,
    num_ctx: int,
    timeout: int = 600,
) -> dict[str, Any]:
    route = article_data.get("route", "")
    locales_map = article_data.get("locales", {})
    vi_art = locales_map.get(SOURCE_LOCALE, {})

    all_issues: list[dict[str, str]] = []
    per_locale_summary: dict[str, dict[str, Any]] = {}

    for loc in target_locales:
        tgt_art = locales_map.get(loc, {"status": "missing"})
        tgt_url = tgt_art.get("url") or f"{BASE_SITE_URL}/{loc}{route}"

        rule_issues, skip_llm = detect_fast_rule_issues(vi_art, tgt_art, loc)
        loc_issues = list(rule_issues)
        notes: list[str] = []

        if not skip_llm:
            chunks = build_llm_chunks(vi_art, tgt_art, max_blocks, max_chars_per_block, chunk_size)
            seen: set[tuple[str, str]] = set()
            for chunk in chunks:
                res = call_ollama_audit(
                    ollama_url=ollama_url,
                    model=model,
                    route=route,
                    locale=loc,
                    chunk=chunk,
                    num_ctx=num_ctx,
                    timeout=timeout,
                )
                for iss in res.get("issues", []):
                    if is_noop_suggestion(iss.get("target_text", ""), iss.get("suggestion", "")):
                        continue
                    # Các chunk "segments" chồng lấn nhau -> loại lỗi trùng
                    key = (normalize_text(iss.get("vi_text", ""))[:120], normalize_text(iss.get("target_text", ""))[:120])
                    if key != ("", "") and key in seen:
                        continue
                    seen.add(key)
                    loc_issues.append(iss)
                note = normalize_text(res.get("overall_note", ""))
                if note:
                    notes.append(note)

        # Gắn thêm locale và route/url cụ thể cho từng dòng lỗi
        for iss in loc_issues:
            all_issues.append(
                {
                    "locale": loc,
                    "route": f"/{loc}{route}",
                    "url": tgt_url,
                    "field": iss.get("field", ""),
                    "vi_text": iss.get("vi_text", ""),
                    "target_text": iss.get("target_text", ""),
                    "severity": iss.get("severity", "MEDIUM").upper(),
                    "error_type": iss.get("error_type", ""),
                    "reason": iss.get("reason", ""),
                    "suggestion": iss.get("suggestion", ""),
                }
            )

        counts = {k: 0 for k in ("CRITICAL", "HIGH", "MEDIUM", "LOW")}
        for iss in loc_issues:
            sev = iss.get("severity", "MEDIUM").upper()
            if sev in counts:
                counts[sev] += 1

        max_sev = "OK"
        for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
            if counts[sev] > 0:
                max_sev = sev
                break

        per_locale_summary[loc] = {
            "url": tgt_url,
            "counts": counts,
            "total_issues": len(loc_issues),
            "max_severity": max_sev,
            "note": " ".join(notes)[:200],
        }

    all_issues.sort(key=lambda x: (SEVERITY_RANK.get(x["severity"], 9), x["locale"], x["field"]))

    return {
        "route": route,
        "vi_title": normalize_text(vi_art.get("title", "") or vi_art.get("h1", "")),
        "vi_url": vi_art.get("url") or f"{BASE_SITE_URL}/vi{route}",
        "model": model,
        "audited_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "per_locale": per_locale_summary,
        "issues": all_issues,
    }


def render_article_markdown(report: dict[str, Any], target_locales: list[str]) -> str:
    route = report["route"]
    vi_title = report["vi_title"] or route
    lines: list[str] = [
        f"# Báo cáo Audit Đa ngôn ngữ: {vi_title}",
        "",
        f"- **Route gốc**: `{route}`",
        f"- **URL Tiếng Việt**: {report['vi_url']}",
        f"- **Model LLM**: `{report['model']}`",
        f"- **Thời gian kiểm tra**: {report['audited_at']}",
        f"- **Tổng số lỗi phát hiện**: `{len(report['issues'])}`",
        "",
        "## 1. Tổng quan theo ngôn ngữ",
        "",
        "| Ngôn ngữ | Route | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]

    for loc in target_locales:
        info = report["per_locale"].get(loc, {})
        c = info.get("counts", {})
        badge = SEVERITY_BADGE.get(info.get("max_severity", "OK"), "🟢 OK")
        lines.append(
            f"| **{loc.upper()}** ({LOCALE_NAMES.get(loc, loc)}) | `/{loc}{route}` | {badge} | "
            f"{c.get('CRITICAL', 0)} | {c.get('HIGH', 0)} | {c.get('MEDIUM', 0)} | {c.get('LOW', 0)} | "
            f"**{info.get('total_issues', 0)}** |"
        )

    lines.extend(["", "## 2. Bảng chi tiết lỗi dịch cần sửa", ""])
    if not report["issues"]:
        lines.append("✅ Không phát hiện lỗi dịch đáng kể nào ở các ngôn ngữ đã kiểm tra.")
    else:
        lines.append(
            "| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |"
        )
        lines.append("| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |")
        for iss in report["issues"]:
            badge = SEVERITY_BADGE.get(iss["severity"], iss["severity"])
            fix_col = escape_md_cell(iss["reason"], 180)
            if iss["suggestion"]:
                fix_col += f" **→ Gợi ý:** {escape_md_cell(iss['suggestion'], 200)}"
            lines.append(
                f"| **{iss['locale'].upper()}** | `{iss['route']}` | `{escape_md_cell(iss['field'], 40)}` | "
                f"{escape_md_cell(iss['vi_text'], 220)} | {escape_md_cell(iss['target_text'], 220)} | "
                f"{badge} | `{iss['error_type']}` | {fix_col} |"
            )

    lines.append("")
    return "\n".join(lines)


def flatten_i18n(obj: Any, prefix: str = "") -> dict[str, str]:
    out: dict[str, str] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten_i18n(v, f"{prefix}.{k}" if prefix else str(k)))
    else:
        out[prefix] = "" if obj is None else str(obj)
    return out


def audit_i18n_section(
    section: str,
    vi_flat: dict[str, str],
    target_flats: dict[str, dict[str, str]],
    target_locales: list[str],
    ollama_url: str,
    model: str,
    num_ctx: int,
    timeout: int,
    i18n_chunk_size: int = 25,
) -> dict[str, Any]:
    all_issues: list[dict[str, str]] = []
    per_locale_summary: dict[str, dict[str, Any]] = {}

    for loc in target_locales:
        loc_issues: list[dict[str, str]] = []
        pairs: list[dict[str, str]] = []
        tgt_map = target_flats.get(loc, {})
        for key, vi_val in vi_flat.items():
            vi_norm = normalize_text(vi_val)
            t_val = tgt_map.get(key)
            if t_val is None or not normalize_text(t_val):
                loc_issues.append(
                    {
                        "field": key,
                        "vi_text": vi_norm,
                        "target_text": "(Thiếu key / trống)",
                        "severity": "CRITICAL",
                        "error_type": "missing_content",
                        "reason": f"Thiếu bản dịch UI cho key `{key}` ở ngôn ngữ {loc.upper()}.",
                        "suggestion": f"Bổ sung bản dịch UI sang {LOCALE_NAMES.get(loc, loc)}.",
                    }
                )
            else:
                pairs.append({"field": key, "vi": vi_norm, "target": normalize_text(t_val)})

        seen_keys: set[tuple[str, str]] = set()
        for start in range(0, len(pairs), i18n_chunk_size):
            chunk = {"mode": "pairs", "pairs": pairs[start : start + i18n_chunk_size]}
            llm_res = call_ollama_audit(
                ollama_url=ollama_url,
                model=model,
                locale=loc,
                route=f"i18n:{section}",
                chunk=chunk,
                num_ctx=num_ctx,
                timeout=timeout,
            )
            for iss in llm_res.get("issues", []):
                if is_noop_suggestion(iss.get("target_text", ""), iss.get("suggestion", "")):
                    continue
                fld = normalize_text(iss.get("field", ""))
                tgt_txt = normalize_text(iss.get("target_text", ""))
                dk = (fld, tgt_txt)
                if dk in seen_keys:
                    continue
                seen_keys.add(dk)
                loc_issues.append(iss)

        counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for iss in loc_issues:
            sev = iss.get("severity", "MEDIUM").upper()
            if sev not in counts:
                sev = "MEDIUM"
            counts[sev] += 1
            fld = normalize_text(iss.get("field", ""))
            all_issues.append(
                {
                    "locale": loc,
                    "field": fld,
                    "vi_text": normalize_text(iss.get("vi_text", "")) or normalize_text(vi_flat.get(fld, "")),
                    "target_text": normalize_text(iss.get("target_text", "")),
                    "severity": sev,
                    "error_type": iss.get("error_type", ""),
                    "reason": iss.get("reason", ""),
                    "suggestion": iss.get("suggestion", ""),
                }
            )

        max_sev = "OK"
        for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
            if counts[sev] > 0:
                max_sev = sev
                break
        per_locale_summary[loc] = {
            "counts": counts,
            "total_issues": sum(counts.values()),
            "max_severity": max_sev,
        }

    all_issues.sort(key=lambda x: (SEVERITY_RANK.get(x["severity"], 9), x["locale"], x["field"]))
    return {
        "section": section,
        "key_count": len(vi_flat),
        "model": model,
        "audited_at": now_vn().strftime("%Y-%m-%d %H:%M:%S +07"),
        "per_locale": per_locale_summary,
        "issues": all_issues,
    }


I18N_SECTION_ROUTES: dict[str, str] = {
    "common": "/* (toàn site)",
    "home": "/",
    "vanHoa": "/van-hoa",
    "restore": "/dong-chay-thoi-gian",
    "keChuyen": "/ke-chuyen",
    "chatbot": "/chat",
    "heritage": "/van-hoa/*",
}


def render_i18n_markdown(report: dict[str, Any], target_locales: list[str]) -> str:
    sec = report["section"]
    sec_route = I18N_SECTION_ROUTES.get(sec, "/*")
    lines: list[str] = [
        f"# Báo cáo Audit Giao diện UI (i18n): `{sec}`",
        "",
        f"- **Nhóm key**: `{sec}` (`{report['key_count']}` keys)",
        f"- **Route áp dụng**: `{sec_route}`",
        f"- **Nguồn dữ liệu**: `data/i18n/<locale>.json`",
        f"- **Model LLM**: `{report['model']}`",
        f"- **Thời gian kiểm tra**: {report['audited_at']}",
        f"- **Tổng số lỗi phát hiện**: `{len(report['issues'])}`",
        "",
        "## 1. Tổng quan theo ngôn ngữ",
        "",
        "| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |",
        "| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for loc in target_locales:
        info = report["per_locale"].get(loc, {})
        c = info.get("counts", {})
        badge = SEVERITY_BADGE.get(info.get("max_severity", "OK"), "🟢 OK")
        loc_route = f"/{loc}" if sec_route == "/" else f"/{loc}{sec_route}"
        lines.append(
            f"| **{loc.upper()}** ({LOCALE_NAMES.get(loc, loc)}) | `{loc_route}` | `data/i18n/{loc}.json` | {badge} | "
            f"{c.get('CRITICAL', 0)} | {c.get('HIGH', 0)} | {c.get('MEDIUM', 0)} | {c.get('LOW', 0)} | "
            f"**{info.get('total_issues', 0)}** |"
        )

    lines.extend(["", "## 2. Bảng chi tiết lỗi dịch UI cần sửa", ""])
    if not report["issues"]:
        lines.append("✅ Không phát hiện lỗi dịch UI đáng kể nào ở các ngôn ngữ đã kiểm tra.")
    else:
        lines.append(
            "| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |"
        )
        lines.append("| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |")
        for iss in report["issues"]:
            badge = SEVERITY_BADGE.get(iss["severity"], iss["severity"])
            fix_col = escape_md_cell(iss["reason"], 180)
            if iss["suggestion"]:
                fix_col += f" **→ Gợi ý:** {escape_md_cell(iss['suggestion'], 200)}"
            loc_route = f"/{iss['locale']}" if sec_route == "/" else f"/{iss['locale']}{sec_route}"
            lines.append(
                f"| **{iss['locale'].upper()}** | `{loc_route}` | `{escape_md_cell(iss['field'], 55)}` | "
                f"{escape_md_cell(iss['vi_text'], 220)} | {escape_md_cell(iss['target_text'], 220)} | "
                f"{badge} | `{iss['error_type']}` | {fix_col} |"
            )

    lines.append("")
    return "\n".join(lines)


def write_index_markdown(output_dir: Path, index_rows: list[dict[str, Any]], model: str) -> None:
    cat_order = {"i18n": 0, "functional": 1, "articles": 2}
    index_rows.sort(
        key=lambda r: (
            cat_order.get(r.get("category", "articles"), 9),
            -r["critical"],
            -r["high"],
            -r["total_issues"],
            r["route"],
        )
    )
    counts_by_cat: dict[str, int] = {}
    issues_by_cat: dict[str, int] = {}
    for r in index_rows:
        cat = r.get("category", "articles")
        counts_by_cat[cat] = counts_by_cat.get(cat, 0) + 1
        issues_by_cat[cat] = issues_by_cat.get(cat, 0) + r["total_issues"]

    lines = [
        "# Tổng hợp Audit Đa ngôn ngữ Toàn Website (Local LLM)",
        "",
        f"- **Model**: `{model}`",
        f"- **Cập nhật lúc**: {now_vn().strftime('%Y-%m-%d %H:%M:%S +07')}",
        f"- **Tổng số mục đã kiểm tra**: `{len(index_rows)}` "
        f"(UI i18n: `{counts_by_cat.get('i18n', 0)}` nhóm / `{issues_by_cat.get('i18n', 0)}` lỗi | "
        f"Trang chức năng: `{counts_by_cat.get('functional', 0)}` trang / `{issues_by_cat.get('functional', 0)}` lỗi | "
        f"Bài viết: `{counts_by_cat.get('articles', 0)}` bài / `{issues_by_cat.get('articles', 0)}` lỗi)",
        "",
        "| # | Loại | Route / Nhóm | Tiêu đề (VI) | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi | Báo cáo chi tiết |",
        "| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for i, r in enumerate(index_rows, start=1):
        cat = r.get("category", "articles")
        rel = r["md_name"]
        lines.append(
            f"| {i} | `{cat}` | `{r['route']}` | {escape_md_cell(r['title'], 60)} | "
            f"{r['critical']} | {r['high']} | {r['medium']} | {r['low']} | "
            f"**{r['total_issues']}** | [{rel}](./{rel}) |"
        )
    lines.append("")
    (output_dir / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def parse_scopes(scope_str: str) -> list[str]:
    raw = [s.strip().lower() for s in scope_str.split(",") if s.strip()]
    if not raw or "all" in raw:
        return ["i18n", "functional", "articles"]
    valid = [s for s in ("i18n", "functional", "articles") if s in raw]
    return valid or ["i18n", "functional", "articles"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pull repo Audit-website-language, dùng local LLM (Ollama: Qwen/GLM) audit toàn site (i18n UI + 9 trang chức năng + 666 bài viết) và push thẳng lên GitHub."
    )
    parser.add_argument(
        "--repo-url",
        default=REPO_URL,
        help=f"URL repo GitHub (mặc định: {REPO_URL}).",
    )
    parser.add_argument(
        "--repo-dir",
        default="./Audit-website-language",
        help="Thư mục clone/pull repo GitHub (mặc định: ./Audit-website-language).",
    )
    parser.add_argument(
        "--git-branch",
        default="main",
        help="Nhánh GitHub để pull & push báo cáo (mặc định: main).",
    )
    parser.add_argument(
        "--github-token",
        default="",
        help="GitHub Personal Access Token (hoặc đặt biến môi trường GITHUB_TOKEN / GH_TOKEN).",
    )
    parser.add_argument(
        "--git-user-name",
        default="Colab Audit Bot",
        help="Tên tác giả git commit (mặc định: Colab Audit Bot).",
    )
    parser.add_argument(
        "--git-user-email",
        default="colab-audit-bot@users.noreply.github.com",
        help="Email tác giả git commit.",
    )
    parser.add_argument(
        "--reports-root",
        default=DEFAULT_REPORTS_ROOT,
        help=f"Thư mục gốc riêng chứa các đợt báo cáo trong repo (mặc định: {DEFAULT_REPORTS_ROOT}).",
    )
    parser.add_argument(
        "--run-id",
        default="new",
        help="Tên subfolder đợt chạy (mặc định `new`: tạo mới 1 subfolder theo giờ VN `ollama_YYYYMMDD_HHMMSS` để không ghi đè đợt cũ).",
    )
    parser.add_argument(
        "--scope",
        default="all",
        help="Phạm vi audit: `all` (mặc định: i18n + functional + articles) hoặc chọn riêng: `i18n`, `functional`, `articles`, `i18n,functional`.",
    )
    parser.add_argument(
        "--push-every",
        type=int,
        default=0,
        help="Mặc định `0`: chạy xong toàn bộ mới commit & push 1 lần cho đợt chạy đó (hoặc đặt >0 nếu muốn push định kỳ).",
    )
    parser.add_argument(
        "--no-push",
        action="store_true",
        help="Không tự động commit & push lên GitHub (chỉ dùng khi test local).",
    )
    parser.add_argument(
        "--skip-pull",
        action="store_true",
        help="Bỏ qua bước git clone/pull nếu đã có sẵn dữ liệu ở --repo-dir.",
    )
    parser.add_argument(
        "--model",
        default="auto",
        help=(
            "Tên model Ollama. Mặc định `auto`: tự chọn theo VRAM GPU "
            "(>=40GB: qwen2.5:32b | >=14GB (T4/L4): qwen2.5:14b | thấp hơn: qwen2.5:7b). "
            "Có thể chỉ định tay: qwen2.5:14b, qwen3:14b, gemma3:12b..."
        ),
    )
    parser.add_argument(
        "--ollama-url",
        default="http://127.0.0.1:11434",
        help="Endpoint Ollama server (mặc định: http://127.0.0.1:11434).",
    )
    parser.add_argument(
        "--locales",
        default=",".join(DEFAULT_TARGET_LOCALES),
        help="Các ngôn ngữ cần đối chiếu với vi, cách nhau bởi dấu phẩy (mặc định: en,ja,ko,zh,fr,de,es).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Giới hạn tổng số mục chạy thử (0 = chạy toàn bộ).",
    )
    parser.add_argument(
        "--start-from",
        type=int,
        default=0,
        help="Bỏ qua N mục đầu tiên trong hàng đợi.",
    )
    parser.add_argument(
        "--route-filter",
        default="",
        help="Chỉ chạy các mục có route/nhóm chứa chuỗi này (vd: common, /chat, /van-hoa/ha-noi).",
    )
    parser.add_argument(
        "--max-blocks",
        type=int,
        default=0,
        help="Số đoạn VI tối đa kiểm tra mỗi trang/bài (0 = không giới hạn, mặc định).",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=10,
        help="Số đoạn VI gửi mỗi lần gọi LLM (mặc định: 10).",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=600,
        help="Cắt ngắn tối đa số ký tự mỗi đoạn đưa vào LLM để tránh tràn context (mặc định: 600).",
    )
    parser.add_argument(
        "--num-ctx",
        type=int,
        default=8192,
        help="Context window cho Ollama (mặc định: 8192).",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=600,
        help="Timeout (giây) mỗi lần gọi LLM (mặc định: 600, model 14B trên T4 có thể mất vài phút/chunk).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Chạy lại và ghi đè cả những mục đã có file .md báo cáo.",
    )
    return parser.parse_known_args()[0]


def main() -> int:
    args = parse_args()
    github_token = resolve_github_token(args.github_token)
    if not args.no_push and not github_token:
        print(
            "LỖI: Chưa có GitHub token để push báo cáo lên GitHub.\n"
            "Hãy truyền --github-token <TOKEN> hoặc đặt biến môi trường GITHUB_TOKEN / GH_TOKEN\n"
            "(hoặc thêm --no-push nếu chỉ muốn chạy thử local)."
        )
        return 1

    repo_dir = Path(args.repo_dir)
    scopes = parse_scopes(args.scope)

    target_locales = [
        loc.strip().lower()
        for loc in args.locales.split(",")
        if loc.strip() and loc.strip().lower() != SOURCE_LOCALE
    ]

    # Clone TRƯỚC khi tạo output_dir: thư mục báo cáo nằm trong repo_dir, nếu tạo trước
    # thì `git clone` sẽ lỗi vì thư mục đích đã tồn tại và không rỗng.
    if not args.skip_pull:
        print("[1/3] Đang pull dữ liệu mới nhất từ GitHub...")
        sync_repo(
            repo_dir=repo_dir,
            repo_url=args.repo_url,
            branch=args.git_branch,
            reports_root=args.reports_root,
            github_token=github_token,
            sparse=True,
        )
    elif not (repo_dir / "data").exists():
        print(f"Không tìm thấy {repo_dir / 'data'}")
        return 1

    output_dir, run_id = resolve_run_output_dir(
        repo_dir=repo_dir,
        reports_root=args.reports_root,
        run_id=args.run_id,
        prefix=RUN_PREFIX,
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    meta_cache_path = output_dir / "_index_state.json"

    if args.model == "auto":
        args.model = pick_best_model()
    print(f"[2/3] Kiểm tra Ollama & model `{args.model}`...")
    check_ollama_ready(args.ollama_url, args.model)

    # Xây dựng hàng đợi thống nhất: i18n -> functional -> articles
    tasks: list[dict[str, Any]] = []
    i18n_vi_data: dict[str, Any] = {}
    i18n_tgt_data: dict[str, dict[str, Any]] = {}

    if "i18n" in scopes:
        i18n_dir = repo_dir / "data" / "i18n"
        vi_i18n_path = i18n_dir / f"{SOURCE_LOCALE}.json"
        if vi_i18n_path.exists():
            i18n_vi_data = json.loads(vi_i18n_path.read_text(encoding="utf-8"))
            for loc in target_locales:
                lp = i18n_dir / f"{loc}.json"
                i18n_tgt_data[loc] = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else {}
            for sec in i18n_vi_data.keys():
                tasks.append({"category": "i18n", "key": sec, "rel_md": f"i18n/{sec}.md"})

    if "functional" in scopes:
        func_dir = repo_dir / "data" / "functional" / "by-slug"
        if func_dir.exists():
            for fp in sorted(func_dir.glob("*.json")):
                tasks.append({"category": "functional", "path": fp, "key": fp.stem, "rel_md": f"functional/{fp.stem}.md"})

    if "articles" in scopes:
        art_dir = repo_dir / "data" / "articles" / "by-slug"
        if art_dir.exists():
            for fp in sorted(art_dir.glob("*.json")):
                tasks.append({"category": "articles", "path": fp, "key": fp.stem, "rel_md": f"articles/{fp.stem}.md"})

    if args.route_filter:
        flt = args.route_filter.strip("/")
        flt_slug = flt.replace("/", "__")
        tasks = [t for t in tasks if flt in t["key"] or flt_slug in t["key"] or flt in t["rel_md"]]
    if args.start_from > 0:
        tasks = tasks[args.start_from :]
    if args.limit > 0:
        tasks = tasks[: args.limit]

    print(
        f"[3/3] Đợt chạy: `{args.reports_root}/{run_id}` | Phạm vi: {scopes} ({len(tasks)} mục) | "
        f"{len(target_locales)} ngôn ngữ | Auto-push: {'OFF' if args.no_push else f'mỗi {args.push_every} mục'}"
    )

    index_state: dict[str, dict[str, Any]] = {}
    if meta_cache_path.exists():
        index_state = json.loads(meta_cache_path.read_text(encoding="utf-8"))

    t0 = time.time()
    processed = 0
    unpushed = 0

    def flush_git(reason: str) -> None:
        nonlocal unpushed
        if args.no_push or unpushed == 0:
            return
        msg = f"chore(audit-ollama): {run_id} {reason} (+{unpushed} items, total {len(index_state)})"
        if git_commit_and_push(
            repo_dir=repo_dir,
            output_dir=output_dir,
            repo_url=args.repo_url,
            branch=args.git_branch,
            github_token=github_token,
            message=msg,
            git_user_name=args.git_user_name,
            git_user_email=args.git_user_email,
        ):
            unpushed = 0

    try:
        for i, task in enumerate(tasks, start=1):
            cat = task["category"]
            rel_md = task["rel_md"]
            md_path = output_dir / rel_md

            if md_path.exists() and not args.force:
                print(f"  [{i}/{len(tasks)}] Bỏ qua (đã có): {rel_md}")
                continue

            md_path.parent.mkdir(parents=True, exist_ok=True)
            t_start = time.time()

            if cat == "i18n":
                sec = task["key"]
                vi_flat = flatten_i18n(i18n_vi_data.get(sec, {}), sec)
                tgt_flats = {loc: flatten_i18n(i18n_tgt_data.get(loc, {}).get(sec, {}), sec) for loc in target_locales}
                report = audit_i18n_section(
                    section=sec,
                    vi_flat=vi_flat,
                    target_flats=tgt_flats,
                    target_locales=target_locales,
                    ollama_url=args.ollama_url,
                    model=args.model,
                    num_ctx=args.num_ctx,
                    timeout=args.timeout,
                )
                md_path.write_text(render_i18n_markdown(report, target_locales), encoding="utf-8")
                route_label = f"i18n:{sec}"
                title_label = f"UI i18n `{sec}` ({len(vi_flat)} keys)"
            else:
                fpath: Path = task["path"]
                article_data = json.loads(fpath.read_text(encoding="utf-8"))
                route_label = article_data.get("route", fpath.stem)
                report = audit_single_article(
                    article_data=article_data,
                    target_locales=target_locales,
                    ollama_url=args.ollama_url,
                    model=args.model,
                    max_blocks=args.max_blocks,
                    max_chars_per_block=args.max_chars,
                    chunk_size=args.chunk_size,
                    num_ctx=args.num_ctx,
                    timeout=args.timeout,
                )
                md_path.write_text(render_article_markdown(report, target_locales), encoding="utf-8")
                title_label = report["vi_title"]

            c_crit = sum(1 for x in report["issues"] if x["severity"] == "CRITICAL")
            c_high = sum(1 for x in report["issues"] if x["severity"] == "HIGH")
            c_med = sum(1 for x in report["issues"] if x["severity"] == "MEDIUM")
            c_low = sum(1 for x in report["issues"] if x["severity"] == "LOW")

            index_state[rel_md] = {
                "category": cat,
                "route": route_label,
                "title": title_label,
                "md_name": rel_md,
                "critical": c_crit,
                "high": c_high,
                "medium": c_med,
                "low": c_low,
                "total_issues": len(report["issues"]),
            }
            meta_cache_path.write_text(
                json.dumps(index_state, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            write_index_markdown(output_dir, list(index_state.values()), args.model)

            processed += 1
            unpushed += 1
            dt = time.time() - t_start
            print(
                f"  [{i}/{len(tasks)}] [{cat}] {route_label} -> {len(report['issues'])} lỗi "
                f"(CRIT={c_crit}, HIGH={c_high}, MED={c_med}, LOW={c_low}) [{dt:.1f}s]"
            )

            if args.push_every > 0 and unpushed >= args.push_every:
                flush_git("checkpoint")
    except KeyboardInterrupt:
        print("\n⚠️ Đã nhận tín hiệu dừng (Ctrl+C), đang lưu & push tiến độ hiện tại...")
        write_index_markdown(output_dir, list(index_state.values()), args.model)
        flush_git("checkpoint on interrupt")
        print(f"Để chạy tiếp vào đúng thư mục này, chạy lại với: --run-id {run_id} (hoặc --run-id latest)")
        return 130

    write_index_markdown(output_dir, list(index_state.values()), args.model)
    flush_git("completed batch")
    print(
        f"\nHoàn tất! Đã xử lý mới {processed} mục trong {time.time() - t0:.1f}s. "
        f"Thư mục báo cáo: {output_dir.resolve()} (`{args.reports_root}/{run_id}`)"
    )
    return 0


if __name__ == "__main__":
    _rc = main()
    if "ipykernel" not in sys.modules:
        sys.exit(_rc)