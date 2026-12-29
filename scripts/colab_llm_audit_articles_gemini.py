#!/usr/bin/env python3
"""
Gemini Flash-Lite Article Translation Auditor (Colab CPU / Local + Auto GitHub Push)
====================================================================================
Tự động `git clone` / `git pull` dữ liệu bài viết từ repo GitHub:
    https://github.com/Duy-Thong/Audit-website-language
(sparse-checkout `data/articles/by-slug` và `audit-reports`), lọc nhanh các trang thiếu /
fallback chưa dịch bằng rule (0 request), sau đó **gom cả 7 ngôn ngữ (`en`, `ja`,
`ko`, `zh`, `fr`, `de`, `es`) của 1 bài viết vào chung 1 request** gửi lên Gemini API:
  - Model chính: `gemini-3.5-flash-lite` (1M context, 65k output)
  - Tự động fallback sang `gemini-3.1-flash-lite` khi hết quota / gặp 429 liên tiếp
  - Tự kiểm soát tốc độ mặc định 12 RPM (~5s/request) + exponential backoff khi gặp 429/503
  - Xuất báo cáo vào **folder riêng có subfolder theo thời gian chạy (giờ VN UTC+7)**:
    `audit-reports/gemini_YYYYMMDD_HHMMSS/<slug>.md` và `INDEX.md`
  - **Tự động commit & push trực tiếp lên GitHub** bằng `GITHUB_TOKEN` định kỳ mỗi
    `--push-every` bài và khi kết thúc/tạm dừng — KHÔNG cần mount Google Drive.
  - Muốn chạy tiếp vào đúng subfolder gần nhất sau khi tạm dừng: truyền `--run-id latest`.

-----------------------------------------------------------------------------
CÁCH 1 — CHẠY TRÊN GOOGLE COLAB (Chỉ cần CPU thường, hoạt động cả khi repo Private)
-----------------------------------------------------------------------------
1. Bật 2 secret ở biểu tượng chìa khóa (Colab Secrets) bên trái:
     - `GEMINI_API_KEY`
     - `GITHUB_TOKEN` (PAT có quyền push vào repo)
2. Cell 1 (cài thư viện 1 lần):
     !pip -q install -U google-genai
3. Cell 2: dán trực tiếp toàn bộ nội dung file này vào cell rồi bấm ▶ Run
   (hoặc upload file lên Colab rồi chạy `!python3 colab_llm_audit_articles_gemini.py`).

-----------------------------------------------------------------------------
CÁCH 2 — CHẠY LOCAL / TERMINAL CLI
-----------------------------------------------------------------------------
export GEMINI_API_KEY="..."
export GITHUB_TOKEN="..."
python3 scripts/colab_llm_audit_articles_gemini.py --scope all --push-every 10

# Chạy tiếp vào đúng subfolder gần nhất nếu bị tạm dừng:
python3 scripts/colab_llm_audit_articles_gemini.py --run-id latest
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

from google import genai
from google.genai import types

REPO_URL = "https://github.com/Duy-Thong/Audit-website-language.git"
BASE_SITE_URL = "https://v3-deepculture.vercel.app"
SOURCE_LOCALE = "vi"
DEFAULT_REPORTS_ROOT = "audit-reports"
RUN_PREFIX = "gemini"
VN_TZ = timezone(timedelta(hours=7))

DEFAULT_MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
DEFAULT_TARGET_LOCALES = ["en", "ja", "ko", "zh", "fr", "de", "es"]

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

SEVERITY_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "OK": 4}
SEVERITY_BADGE = {
    "CRITICAL": "🔴 CRITICAL",
    "HIGH": "🟠 HIGH",
    "MEDIUM": "🟡 MEDIUM",
    "LOW": "🔵 LOW",
    "OK": "🟢 OK",
}

# Tập ký tự tiếng Việt đặc trưng để phát hiện nhanh bài bị fallback chưa dịch
VI_STRICT_RE = re.compile(
    r"[ăĂđĐơƠưƯảãạấầẩẫậắằẳẵặẻẽẹếềểễệỉĩịỏõọốồổỗộớờởỡợủũụứừửữựỷỹỵ"
    r"ẢÃẠẤẦẨẪẬẮẰẲẴẶẺẼẸẾỀỂỄỆỈĨỊỎÕỌỐỒỔỖỘỚỜỞỠỢỦŨỤỨỪỬỮỰỶỸỴ]"
)


class AllModelsExhaustedError(RuntimeError):
    """Raised when every configured Gemini model has exhausted its quota."""


class FatalGeminiConfigError(RuntimeError):
    """Raised on non-retryable auth/config errors (e.g. invalid API key)."""


class RateLimiter:
    """Giới hạn nhịp gọi API đều theo RPM để tránh chạm ngưỡng 15 RPM / 250K TPM."""

    def __init__(self, rpm: float = 12.0) -> None:
        self.min_interval = 60.0 / max(rpm, 0.1)
        self._last_ts = 0.0

    def wait(self) -> None:
        now = time.monotonic()
        elapsed = now - self._last_ts
        if self._last_ts > 0 and elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        self._last_ts = time.monotonic()


def now_vn() -> datetime:
    return datetime.now(VN_TZ)


def _get_colab_secret(name: str) -> str:
    try:
        from google.colab import userdata  # type: ignore
        val = userdata.get(name)
        return val.strip() if isinstance(val, str) else ""
    except Exception:
        return ""


def resolve_gemini_api_key() -> str:
    for val in (os.environ.get("GEMINI_API_KEY", ""), _get_colab_secret("GEMINI_API_KEY")):
        if val and val.strip():
            return val.strip()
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
        run_cmd(["git", "pull", "--rebase", "--autostash", auth_url, branch], cwd=repo_dir, secrets=secrets)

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


def escape_md_cell(text: str, max_len: int = 240) -> str:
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
    Lọc nhanh lỗi cứng trước khi gửi lên Gemini (tốn 0 request):
    - Trang thiếu / redirect -> CRITICAL, skip Gemini cho ngôn ngữ này.
    - Nội dung trống -> CRITICAL, skip Gemini.
    - >= 70% đoạn dài giống hệt bản VI hoặc còn dày đặc dấu tiếng Việt -> CRITICAL (fallback chưa dịch), skip Gemini.
    """
    issues: list[dict[str, str]] = []
    status = tgt_art.get("status", "missing")
    if status != "ok":
        issues.append(
            {
                "locale": locale,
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
                "locale": locale,
                "field": "blocks",
                "vi_text": f"{len(vi_blocks)} đoạn nội dung",
                "target_text": "(Trống)",
                "severity": "CRITICAL",
                "error_type": "missing_content",
                "reason": "Nội dung chính của bài viết bị trống hoàn toàn.",
                "suggestion": f"Bổ sung bản dịch nội dung sang {LOCALE_NAMES.get(locale, locale)}.",
            }
        )
        return issues, True

    vi_set = set(vi_blocks)
    long_tgt = [b for b in tgt_blocks if len(b) >= 25]
    same_as_vi = [b for b in long_tgt if b in vi_set]
    vi_diacritic_blocks = [b for b in long_tgt if len(VI_STRICT_RE.findall(b)) >= 3]

    if long_tgt and (
        len(same_as_vi) / len(long_tgt) >= 0.7
        or len(vi_diacritic_blocks) / len(long_tgt) >= 0.7
    ):
        sample_vi = vi_blocks[0] if vi_blocks else ""
        sample_tgt = same_as_vi[0] if same_as_vi else vi_diacritic_blocks[0]
        issues.append(
            {
                "locale": locale,
                "field": "full_article",
                "vi_text": sample_vi,
                "target_text": sample_tgt,
                "severity": "CRITICAL",
                "error_type": "untranslated",
                "reason": (
                    f"Phần lớn bài viết ({max(len(same_as_vi), len(vi_diacritic_blocks))}/{len(long_tgt)} đoạn dài) "
                    f"đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch {locale.upper()})."
                ),
                "suggestion": f"Dịch toàn bộ nội dung bài viết sang {LOCALE_NAMES.get(locale, locale)}.",
            }
        )
        return issues, True

    return issues, False


def build_article_payloads_for_gemini(
    vi_art: dict[str, Any],
    locales_to_check: dict[str, dict[str, Any]],
    max_blocks: int,
    max_chars_per_block: int,
    chunk_size: int = 25,
    overlap: int = 2,
) -> list[dict[str, Any]]:
    """Chia trang/bài viết thành các chunk nhỏ (mặc định 25 đoạn/lần) để Gemini không bỏ sót lỗi ở bài dài."""

    def clip(text: str) -> str:
        s = normalize_text(text)
        if max_chars_per_block > 0 and len(s) > max_chars_per_block:
            return s[:max_chars_per_block]
        return s

    def clean_blocks(art: dict[str, Any]) -> list[str]:
        blks = [clip(b) for b in art.get("blocks", []) if normalize_text(b)]
        return blks[:max_blocks] if max_blocks > 0 else blks

    vi_blocks = clean_blocks(vi_art)
    tgt_blocks_map = {loc: clean_blocks(art) for loc, art in locales_to_check.items()}
    n_vi = len(vi_blocks)

    # 95% bài viết (<= 25 đoạn) giữ nguyên 1 request duy nhất
    if n_vi <= chunk_size or chunk_size <= 0:
        return [
            {
                "chunk_info": "full",
                "source_vi": {
                    "title": clip(vi_art.get("title", "")),
                    "description": clip(vi_art.get("description", "")),
                    "h1": clip(vi_art.get("h1", "")),
                    "block_count": n_vi,
                    "blocks": [{"idx": i + 1, "text": txt} for i, txt in enumerate(vi_blocks)],
                },
                "translations": {
                    loc: {
                        "title": clip(art.get("title", "")),
                        "description": clip(art.get("description", "")),
                        "h1": clip(art.get("h1", "")),
                        "block_count": len(tgt_blocks_map[loc]),
                        "blocks": [{"idx": i + 1, "text": txt} for i, txt in enumerate(tgt_blocks_map[loc])],
                    }
                    for loc, art in locales_to_check.items()
                },
            }
        ]

    payloads: list[dict[str, Any]] = []
    for idx, start in enumerate(range(0, n_vi, chunk_size)):
        end = min(n_vi, start + chunk_size)
        is_first = idx == 0
        src_vi: dict[str, Any] = {
            "block_range": f"{start + 1}-{end}/{n_vi}",
            "blocks": [{"idx": i + 1, "text": vi_blocks[i]} for i in range(start, end)],
        }
        if is_first:
            src_vi["title"] = clip(vi_art.get("title", ""))
            src_vi["description"] = clip(vi_art.get("description", ""))
            src_vi["h1"] = clip(vi_art.get("h1", ""))

        trans: dict[str, Any] = {}
        for loc, art in locales_to_check.items():
            tb = tgt_blocks_map[loc]
            n_t = len(tb)
            if n_t == n_vi:
                t_start, t_end = start, end
            elif n_t == 0:
                t_start, t_end = 0, 0
            else:
                t_start = max(0, int(round(start * n_t / n_vi)) - overlap)
                t_end = min(n_t, int(round(end * n_t / n_vi)) + overlap)
            t_obj: dict[str, Any] = {
                "block_range": f"{t_start + 1}-{t_end}/{n_t}" if t_end > t_start else f"0/{n_t}",
                "blocks": [{"idx": i + 1, "text": tb[i]} for i in range(t_start, t_end)],
            }
            if is_first:
                t_obj["title"] = clip(art.get("title", ""))
                t_obj["description"] = clip(art.get("description", ""))
                t_obj["h1"] = clip(art.get("h1", ""))
            trans[loc] = t_obj

        payloads.append(
            {
                "chunk_info": f"part {idx + 1} (vi blocks {start + 1}-{end}/{n_vi}; có overlap ở mép, chỉ báo missing_content nếu mất hẳn ý)",
                "source_vi": src_vi,
                "translations": trans,
            }
        )
    return payloads


def build_response_schema(active_locales: list[str]) -> types.Schema:
    return types.Schema(
        type=types.Type.OBJECT,
        properties={
            "issues": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "locale": types.Schema(type=types.Type.STRING, enum=active_locales),
                        "field": types.Schema(type=types.Type.STRING),
                        "vi_text": types.Schema(type=types.Type.STRING),
                        "target_text": types.Schema(type=types.Type.STRING),
                        "severity": types.Schema(
                            type=types.Type.STRING,
                            enum=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
                        ),
                        "error_type": types.Schema(
                            type=types.Type.STRING,
                            enum=[
                                "untranslated",
                                "missing_content",
                                "mistranslated",
                                "cultural_term_error",
                                "unnatural_phrasing",
                                "truncated_or_broken",
                            ],
                        ),
                        "reason": types.Schema(type=types.Type.STRING),
                        "suggestion": types.Schema(type=types.Type.STRING),
                    },
                    required=[
                        "locale",
                        "field",
                        "vi_text",
                        "target_text",
                        "severity",
                        "error_type",
                        "reason",
                        "suggestion",
                    ],
                ),
            ),
        },
        required=["issues"],
    )


class GeminiAuditorClient:
    """Quản lý gọi Gemini API với RPM limiter, retry 429/503 và auto-fallback giữa các model."""

    def __init__(
        self,
        api_key: str,
        models: list[str],
        rpm: float = 12.0,
        max_retries_per_model: int = 4,
        max_output_tokens: int = 32768,
    ) -> None:
        self.client = genai.Client(api_key=api_key)
        self.models = list(models)
        self.current_idx = 0
        self.limiter = RateLimiter(rpm=rpm)
        self.max_retries_per_model = max_retries_per_model
        self.max_output_tokens = max_output_tokens
        self.requests_by_model: dict[str, int] = {m: 0 for m in models}

    @property
    def current_model(self) -> str:
        return self.models[self.current_idx]

    @staticmethod
    def _classify_error(exc: Exception) -> str:
        """Phân loại lỗi: 'auth', 'not_found', 'daily_quota', 'rate_limit', hoặc 'transient'."""
        msg = str(exc).lower()
        if any(k in msg for k in ("api_key_invalid", "invalid api key", "permission_denied", "401", "403")):
            return "auth"
        if "404" in msg or ("model" in msg and "not found" in msg):
            return "not_found"
        if any(k in msg for k in ("perday", "per_day", "daily", "requestsperday", "rpd")):
            return "daily_quota"
        if any(k in msg for k in ("429", "resource_exhausted", "rate", "quota", "503", "unavailable", "overloaded")):
            return "rate_limit"
        return "transient"

    def _call_with_fallback(
        self,
        label: str,
        system_instruction: str,
        user_content: str,
        active_locales: list[str],
    ) -> tuple[dict[str, Any], str]:
        schema = build_response_schema(active_locales)
        saw_quota_error = False
        last_err: Exception | None = None

        while self.current_idx < len(self.models):
            model_name = self.current_model
            model_quota_hit = False
            model_not_found = False

            for attempt in range(1, self.max_retries_per_model + 1):
                self.limiter.wait()
                try:
                    resp = self.client.models.generate_content(
                        model=model_name,
                        contents=user_content,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.0,
                            max_output_tokens=self.max_output_tokens,
                            response_mime_type="application/json",
                            response_schema=schema,
                        ),
                    )
                    self.requests_by_model[model_name] = self.requests_by_model.get(model_name, 0) + 1
                    raw_text = (resp.text or "").strip()
                    if not raw_text:
                        raise ValueError("Gemini trả về nội dung rỗng (resp.text=None/empty).")
                    parsed = json.loads(raw_text)
                    if isinstance(parsed, dict) and isinstance(parsed.get("issues"), list):
                        return parsed, model_name
                    raise ValueError(f"JSON không đúng cấu trúc mong đợi: {raw_text[:200]}")
                except Exception as exc:
                    last_err = exc
                    kind = self._classify_error(exc)
                    if kind == "auth":
                        raise FatalGeminiConfigError(f"Lỗi xác thực Gemini API ({model_name}): {exc}") from exc
                    if kind == "not_found":
                        print(f"    ! Model `{model_name}` không tồn tại / không khả dụng (404): {exc}")
                        model_not_found = True
                        break
                    if kind == "daily_quota":
                        print(f"    ! Model `{model_name}` đã chạm quota ngày (RPD): {exc}")
                        model_quota_hit = True
                        saw_quota_error = True
                        break
                    if kind == "rate_limit":
                        model_quota_hit = True
                        saw_quota_error = True
                        wait_s = min(60.0, (2**attempt) * 3.0 + random.uniform(0.5, 2.0))
                        print(
                            f"    ! [{model_name}] 429/503 (lần {attempt}/{self.max_retries_per_model}) — "
                            f"đợi {wait_s:.1f}s..."
                        )
                        time.sleep(wait_s)
                        continue

                    wait_s = attempt * 3.0
                    print(
                        f"    ! [{model_name}] Lỗi tạm thời (lần {attempt}/{self.max_retries_per_model}): "
                        f"{exc} — đợi {wait_s:.1f}s..."
                    )
                    time.sleep(wait_s)

            # Fallback sang model tiếp theo khi model hiện tại hết quota / 404
            if self.current_idx + 1 < len(self.models) and (model_quota_hit or model_not_found):
                next_model = self.models[self.current_idx + 1]
                print(f"    >>> Tự động fallback từ `{model_name}` sang `{next_model}`!")
                self.current_idx += 1
                continue

            if saw_quota_error and self.current_idx + 1 >= len(self.models):
                raise AllModelsExhaustedError(
                    f"Tất cả model {self.models} đều đã chạm giới hạn quota/429. "
                    "Tiến độ đã được lưu, bạn có thể chạy lại sau để tiếp tục."
                )

            # Lỗi tạm thời/parse JSON riêng mục này -> không hủy cả batch như hết quota
            print(f"    ! Bỏ qua kết quả LLM mục `{label}` do lỗi sau {self.max_retries_per_model} lần thử: {last_err}")
            return {"issues": []}, f"{model_name} (error)"

        raise AllModelsExhaustedError("Không còn model nào khả dụng.")

    def audit_article_multilingual(
        self,
        route: str,
        payload: dict[str, Any],
        active_locales: list[str],
    ) -> tuple[dict[str, Any], str]:
        """Gửi 1 request duy nhất chứa bản VI + toàn bộ ngôn ngữ cần check của 1 bài viết / trang."""
        lang_desc = ", ".join(f"{loc} ({LOCALE_NAMES.get(loc, loc)})" for loc in active_locales)
        system_instruction = (
            "Bạn là chuyên gia QA bản địa hóa (Localization QA) cho website di sản văn hóa Việt Nam "
            "(Deep Culture - PTIT). Bạn sẽ nhận 1 trang/bài viết gồm bản gốc Tiếng Việt (`source_vi`) và "
            f"các bản dịch sang nhiều ngôn ngữ: {lang_desc}.\n\n"
            "Nhiệm vụ: Đối chiếu từng ngôn ngữ trong `translations` so với `source_vi` (gồm `title`, "
            "`description`, `h1`, và toàn bộ `blocks`) và CHỈ báo cáo những chỗ CÓ LỖI vào mảng `issues`.\n\n"
            "Quy tắc căn chỉnh đoạn (RẤT QUAN TRỌNG):\n"
            "- Một số ngôn ngữ có `block_count` khác `source_vi` do tách/gộp đoạn khi dịch. "
            "Hãy đối chiếu theo Ý NGHĨA trên toàn bài, KHÔNG mặc định `block[i]` của ngôn ngữ đích "
            "phải khớp đúng số thứ tự `block[i]` của tiếng Việt. Chỉ báo `missing_content` khi ý đó "
            "thực sự biến mất khỏi toàn bộ bản dịch.\n"
            "- Tên riêng tiếng Việt (địa danh, nhân vật, di tích, món ăn như Hà Nội, Huế, Phở, Áo dài...) "
            "được giữ nguyên hoặc chuyển tự hợp lý là ĐÚNG, không báo lỗi `untranslated`.\n\n"
            "Quy tắc chấm mức độ sai (`severity`):\n"
            "- CRITICAL: Chưa dịch / còn sót nguyên câu tiếng Việt, thiếu đoạn nội dung quan trọng, hoặc dịch sai hoàn toàn ý nghĩa lịch sử/văn hóa.\n"
            "- HIGH: Dịch sai nghĩa rõ rệt, sai thuật ngữ di sản/tôn giáo/triều đại Việt Nam (đình, chùa, đền, lễ hội, làng nghề...), hoặc sai địa danh.\n"
            "- MEDIUM: Đúng ý chính nhưng diễn đạt gượng gạo kiểu máy dịch, câu cụt/vỡ ngữ pháp, hoặc lặp từ bất thường.\n"
            "- LOW: Lỗi nhỏ về sắc thái, viết hoa, dấu câu, hoặc cách gọi tên riêng chưa đồng nhất.\n\n"
            "Lưu ý bắt buộc:\n"
            "- Nếu đoạn dịch ĐÃ KHỚP và TỰ NHIÊN, KHÔNG đưa vào `issues`.\n"
            "- Ghi rõ `field` là `title`, `description`, `h1`, hoặc `block[i]` (theo `idx` của bản dịch).\n"
            "- `vi_text` và `target_text` trích NGUYÊN VĂN ngắn gọn đúng câu/cụm bị lỗi (<= 220 ký tự).\n"
            "- `reason` viết bằng Tiếng Việt ngắn gọn (<= 25 từ). `suggestion` là bản dịch đề xuất bằng đúng ngôn ngữ đích của lỗi đó.\n"
            "- Trả về JSON đúng schema."
        )
        user_content = (
            f"Route: {route}\n"
            f"Dữ liệu đối chiếu (JSON):\n"
            f"{json.dumps(payload, ensure_ascii=False)}"
        )
        return self._call_with_fallback(route, system_instruction, user_content, active_locales)

    def audit_i18n_multilingual(
        self,
        section: str,
        payload: dict[str, Any],
        active_locales: list[str],
    ) -> tuple[dict[str, Any], str]:
        """Gửi 1 request chứa toàn bộ UI keys của 1 nhóm i18n trên cả 7 ngôn ngữ."""
        lang_desc = ", ".join(f"{loc} ({LOCALE_NAMES.get(loc, loc)})" for loc in active_locales)
        system_instruction = (
            "Bạn là chuyên gia QA bản địa hóa giao diện (UI Localization QA) cho website di sản văn hóa Việt Nam "
            "(Deep Culture - PTIT). Bạn sẽ nhận 1 nhóm chuỗi giao diện (`messages` i18n) gồm bản gốc Tiếng Việt "
            f"(`source_vi`) và các bản dịch: {lang_desc}.\n\n"
            "Nhiệm vụ: Đối chiếu từng `key` ở mỗi ngôn ngữ trong `translations` so với `source_vi` và CHỈ báo cáo "
            "những key CÓ LỖI vào mảng `issues`.\n\n"
            "Quy tắc đặc thù cho chuỗi UI:\n"
            "- Tên thương hiệu (`Deep Culture`, `PTIT`, `AI`, `3D`, `VR`) hoặc tên riêng tiếng Việt giữ nguyên là ĐÚNG.\n"
            "- Biến placeholder như `{count}`, `{name}`, `{year}` bắt buộc phải giữ nguyên tên biến; nếu bị dịch hoặc làm mất biến -> báo `CRITICAL` (`truncated_or_broken`).\n"
            "- **Mảnh ghép câu (`*Prefix`, `*Suffix`, `*Template`, `countPrefix*`)**: Các key có tên chứa `Prefix`, `Suffix`, `Template` (vd: `seo.countPrefixWithTotal` = `Explore {count} places of `) là mảnh ghép để nối tiếp với chuỗi khác khi render; **KHÔNG** báo lỗi câu bị cụt hay dư giới từ cuối.\n"
            "- **Nhãn `(VI)` trên tab media (vd: `Podcast (VI)`, `Audio (VI)`)**: Đây là **chủ ý UX** báo trước nội dung media chỉ có tiếng Việt; **KHÔNG** đề xuất xóa `(VI)`.\n"
            "- **Định dạng khoảng trắng/đơn vị theo ngôn ngữ (vd: `100 %` ở FR/DE/ES)**: Hợp lệ theo quy ước typography từng nước; **KHÔNG** báo lỗi nếu `suggestion` giống hệt `target_text`.\n"
            "- Chỉ chấm `CRITICAL` khi thật sự còn sót tiếng Việt chưa dịch (`untranslated`), thiếu key (`missing_content`), hoặc mất/hỏng placeholder `{...}` (`truncated_or_broken`).\n"
            "- Dịch sai nghĩa UI / sai nút hành động / sai thuật ngữ văn hóa -> `HIGH`.\n"
            "- Dịch cứng nhắc kiểu máy dịch, quá dài làm vỡ nút UI, hoặc thiếu đồng nhất rõ rệt -> `MEDIUM`.\n"
            "- Lỗi nhỏ về viết hoa / dấu câu / sắc thái -> `LOW`.\n\n"
            "Lưu ý bắt buộc:\n"
            "- Nếu bản dịch đã khớp và tự nhiên cho UI, KHÔNG đưa vào `issues`.\n"
            "- `field` phải ghi chính xác tên key i18n (vd: `common.nav.home`).\n"
            "- `vi_text` và `target_text` trích nguyên văn giá trị của key đó.\n"
            "- `reason` viết bằng Tiếng Việt ngắn gọn (<= 25 từ). `suggestion` là bản dịch UI đề xuất bằng đúng ngôn ngữ đích.\n"
            "- Trả về JSON đúng schema."
        )
        user_content = (
            f"Nhóm i18n UI: {section}\n"
            f"Dữ liệu đối chiếu (JSON):\n"
            f"{json.dumps(payload, ensure_ascii=False)}"
        )
        return self._call_with_fallback(f"i18n:{section}", system_instruction, user_content, active_locales)


def audit_single_article(
    article_data: dict[str, Any],
    target_locales: list[str],
    auditor: GeminiAuditorClient,
    max_blocks: int,
    max_chars_per_block: int,
) -> dict[str, Any]:
    route = article_data.get("route", "")
    locales_map = article_data.get("locales", {})
    vi_art = locales_map.get(SOURCE_LOCALE, {})

    all_issues: list[dict[str, str]] = []
    locales_need_gemini: dict[str, dict[str, Any]] = {}
    used_model = "rule-only (0 API call)"

    # Bước 1: Lọc nhanh bằng rule cho từng ngôn ngữ
    for loc in target_locales:
        tgt_art = locales_map.get(loc, {"status": "missing"})
        rule_issues, skip_llm = detect_fast_rule_issues(vi_art, tgt_art, loc)
        all_issues.extend(rule_issues)
        if not skip_llm:
            locales_need_gemini[loc] = tgt_art

    # Bước 2: Chia chunk vừa phải (<= 25 đoạn/request) và gom 7 ngôn ngữ vào từng request Gemini
    if locales_need_gemini:
        active_locs = list(locales_need_gemini.keys())
        payloads = build_article_payloads_for_gemini(
            vi_art=vi_art,
            locales_to_check=locales_need_gemini,
            max_blocks=max_blocks,
            max_chars_per_block=max_chars_per_block,
        )
        for payload in payloads:
            res, used_model = auditor.audit_article_multilingual(
                route=route,
                payload=payload,
                active_locales=active_locs,
            )
            for iss in res.get("issues", []):
                all_issues.append(iss)

    # Chuẩn hóa + khử trùng lặp từng dòng lỗi kèm route/url cụ thể
    formatted_issues: list[dict[str, str]] = []
    seen_keys: set[tuple[str, str, str]] = set()
    per_locale_counts: dict[str, dict[str, int]] = {
        loc: {k: 0 for k in ("CRITICAL", "HIGH", "MEDIUM", "LOW")} for loc in target_locales
    }

    for iss in all_issues:
        loc = iss.get("locale", "").lower()
        if loc not in per_locale_counts:
            continue
        vi_txt = normalize_text(iss.get("vi_text", ""))
        tgt_txt = normalize_text(iss.get("target_text", ""))
        sug_txt = iss.get("suggestion", "")
        if is_noop_suggestion(tgt_txt, sug_txt):
            continue
        dedup_key = (loc, vi_txt, tgt_txt)
        if dedup_key in seen_keys:
            continue
        seen_keys.add(dedup_key)

        sev = iss.get("severity", "MEDIUM").upper()
        if sev not in per_locale_counts[loc]:
            sev = "MEDIUM"
        per_locale_counts[loc][sev] += 1
        tgt_url = (locales_map.get(loc) or {}).get("url") or f"{BASE_SITE_URL}/{loc}{route}"
        formatted_issues.append(
            {
                "locale": loc,
                "route": f"/{loc}{route}",
                "url": tgt_url,
                "field": iss.get("field", ""),
                "vi_text": vi_txt,
                "target_text": tgt_txt,
                "severity": sev,
                "error_type": iss.get("error_type", ""),
                "reason": iss.get("reason", ""),
                "suggestion": iss.get("suggestion", ""),
            }
        )

    formatted_issues.sort(
        key=lambda x: (SEVERITY_RANK.get(x["severity"], 9), x["locale"], x["field"])
    )

    per_locale_summary: dict[str, dict[str, Any]] = {}
    for loc in target_locales:
        counts = per_locale_counts[loc]
        total_loc = sum(counts.values())
        max_sev = "OK"
        for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
            if counts[sev] > 0:
                max_sev = sev
                break
        per_locale_summary[loc] = {
            "url": (locales_map.get(loc) or {}).get("url") or f"{BASE_SITE_URL}/{loc}{route}",
            "counts": counts,
            "total_issues": total_loc,
            "max_severity": max_sev,
        }

    return {
        "route": route,
        "vi_title": normalize_text(vi_art.get("title", "") or vi_art.get("h1", "")),
        "vi_url": vi_art.get("url") or f"{BASE_SITE_URL}/vi{route}",
        "model": used_model,
        "audited_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "per_locale": per_locale_summary,
        "issues": formatted_issues,
    }


def render_article_markdown(report: dict[str, Any], target_locales: list[str]) -> str:
    route = report["route"]
    vi_title = report["vi_title"] or route
    lines: list[str] = [
        f"# Báo cáo Audit Đa ngôn ngữ: {vi_title}",
        "",
        f"- **Route gốc**: `{route}`",
        f"- **URL Tiếng Việt**: {report['vi_url']}",
        f"- **Model kiểm tra**: `{report['model']}`",
        f"- **Thời gian kiểm tra**: {report['audited_at']}",
        f"- **Tổng số lỗi phát hiện**: `{len(report['issues'])}`",
        "",
        "## 1. Tổng quan theo ngôn ngữ",
        "",
        "| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |",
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
                f"| **{iss['locale'].upper()}** | `{iss['route']}` | `{escape_md_cell(iss['field'], 35)}` | "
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


PLACEHOLDER_RE = re.compile(r"\{[a-zA-Z0-9_]+\}")


def audit_i18n_section(
    section: str,
    vi_flat: dict[str, str],
    target_flats: dict[str, dict[str, str]],
    target_locales: list[str],
    auditor: GeminiAuditorClient,
    i18n_chunk_size: int = 30,
) -> dict[str, Any]:
    all_issues: list[dict[str, str]] = []
    translations_payload: dict[str, dict[str, str]] = {loc: {} for loc in target_locales}

    for key, vi_val in vi_flat.items():
        vi_norm = normalize_text(vi_val)
        vi_ph = sorted(PLACEHOLDER_RE.findall(vi_norm))
        for loc in target_locales:
            t_val = target_flats.get(loc, {}).get(key)
            t_norm = normalize_text(t_val or "")
            if t_val is None or not t_norm:
                all_issues.append(
                    {
                        "locale": loc,
                        "field": key,
                        "vi_text": vi_norm,
                        "target_text": "(Thiếu key / trống)",
                        "severity": "CRITICAL",
                        "error_type": "missing_content",
                        "reason": f"Thiếu bản dịch UI cho key `{key}` ở ngôn ngữ {loc.upper()}.",
                        "suggestion": f"Bổ sung bản dịch UI sang {LOCALE_NAMES.get(loc, loc)}.",
                    }
                )
                continue

            t_ph = sorted(PLACEHOLDER_RE.findall(t_norm))
            if vi_ph != t_ph:
                all_issues.append(
                    {
                        "locale": loc,
                        "field": key,
                        "vi_text": vi_norm,
                        "target_text": t_norm,
                        "severity": "CRITICAL",
                        "error_type": "truncated_or_broken",
                        "reason": f"Sai/thiếu biến placeholder ({vi_ph} -> {t_ph}).",
                        "suggestion": f"Giữ nguyên biến {', '.join(vi_ph)} trong bản dịch {loc.upper()}.",
                    }
                )
            elif len(VI_STRICT_RE.findall(t_norm)) >= 2:
                all_issues.append(
                    {
                        "locale": loc,
                        "field": key,
                        "vi_text": vi_norm,
                        "target_text": t_norm,
                        "severity": "CRITICAL",
                        "error_type": "untranslated",
                        "reason": f"Còn sót ký tự tiếng Việt chưa dịch ở key `{key}`.",
                        "suggestion": f"Dịch hoàn toàn sang {LOCALE_NAMES.get(loc, loc)}.",
                    }
                )
            else:
                translations_payload[loc][key] = t_norm

    active_locs = [loc for loc in target_locales if translations_payload.get(loc)]
    used_model = "rule-only (0 API call)"
    if active_locs and vi_flat:
        keys_list = list(vi_flat.keys())
        for start in range(0, len(keys_list), i18n_chunk_size):
            batch_keys = keys_list[start : start + i18n_chunk_size]
            batch_trans = {
                loc: {k: translations_payload[loc][k] for k in batch_keys if k in translations_payload[loc]}
                for loc in active_locs
            }
            batch_locs = [loc for loc in active_locs if batch_trans.get(loc)]
            if not batch_locs:
                continue
            payload = {
                "source_vi": {k: normalize_text(vi_flat[k]) for k in batch_keys},
                "translations": {loc: batch_trans[loc] for loc in batch_locs},
            }
            res, used_model = auditor.audit_i18n_multilingual(section, payload, batch_locs)
            all_issues.extend(res.get("issues", []))

    formatted_issues: list[dict[str, str]] = []
    seen_keys: set[tuple[str, str, str]] = set()
    per_locale_counts: dict[str, dict[str, int]] = {
        loc: {k: 0 for k in ("CRITICAL", "HIGH", "MEDIUM", "LOW")} for loc in target_locales
    }

    for iss in all_issues:
        loc = iss.get("locale", "").lower()
        if loc not in per_locale_counts:
            continue
        fld = normalize_text(iss.get("field", ""))
        vi_txt = normalize_text(iss.get("vi_text", "")) or normalize_text(vi_flat.get(fld, ""))
        tgt_txt = normalize_text(iss.get("target_text", ""))
        sug_txt = iss.get("suggestion", "")
        if is_noop_suggestion(tgt_txt, sug_txt):
            continue
        dedup_key = (loc, fld, tgt_txt)
        if dedup_key in seen_keys:
            continue
        seen_keys.add(dedup_key)

        sev = iss.get("severity", "MEDIUM").upper()
        if sev not in per_locale_counts[loc]:
            sev = "MEDIUM"
        per_locale_counts[loc][sev] += 1
        formatted_issues.append(
            {
                "locale": loc,
                "field": fld,
                "vi_text": vi_txt,
                "target_text": tgt_txt,
                "severity": sev,
                "error_type": iss.get("error_type", ""),
                "reason": iss.get("reason", ""),
                "suggestion": iss.get("suggestion", ""),
            }
        )

    formatted_issues.sort(
        key=lambda x: (SEVERITY_RANK.get(x["severity"], 9), x["locale"], x["field"])
    )

    per_locale_summary: dict[str, dict[str, Any]] = {}
    for loc in target_locales:
        counts = per_locale_counts[loc]
        total_loc = sum(counts.values())
        max_sev = "OK"
        for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
            if counts[sev] > 0:
                max_sev = sev
                break
        per_locale_summary[loc] = {
            "counts": counts,
            "total_issues": total_loc,
            "max_severity": max_sev,
        }

    return {
        "section": section,
        "key_count": len(vi_flat),
        "model": used_model,
        "audited_at": now_vn().strftime("%Y-%m-%d %H:%M:%S +07"),
        "per_locale": per_locale_summary,
        "issues": formatted_issues,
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
        f"- **Model kiểm tra**: `{report['model']}`",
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


def write_index_markdown(output_dir: Path, index_rows: list[dict[str, Any]], models: list[str]) -> None:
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
        "# Tổng hợp Audit Đa ngôn ngữ Toàn Website (Gemini API)",
        "",
        f"- **Model chain**: `{', '.join(models)}`",
        f"- **Cập nhật lúc**: {now_vn().strftime('%Y-%m-%d %H:%M:%S +07')}",
        f"- **Tổng số mục đã kiểm tra**: `{len(index_rows)}` "
        f"(UI i18n: `{counts_by_cat.get('i18n', 0)}` nhóm / `{issues_by_cat.get('i18n', 0)}` lỗi | "
        f"Trang chức năng: `{counts_by_cat.get('functional', 0)}` trang / `{issues_by_cat.get('functional', 0)}` lỗi | "
        f"Bài viết: `{counts_by_cat.get('articles', 0)}` bài / `{issues_by_cat.get('articles', 0)}` lỗi)",
        "",
        "| # | Loại | Route / Nhóm | Tiêu đề (VI) | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi | Model | Báo cáo chi tiết |",
        "| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |",
    ]
    for i, r in enumerate(index_rows, start=1):
        cat = r.get("category", "articles")
        rel = r["md_name"]
        lines.append(
            f"| {i} | `{cat}` | `{r['route']}` | {escape_md_cell(r['title'], 55)} | "
            f"{r['critical']} | {r['high']} | {r['medium']} | {r['low']} | "
            f"**{r['total_issues']}** | `{r.get('model', '')}` | [{rel}](./{rel}) |"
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
        description="Pull repo Audit-website-language, dùng Gemini 3.5/3.1 Flash-Lite audit toàn site (i18n UI + 9 trang chức năng + 666 bài viết) và push thẳng lên GitHub."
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
        help="Tên subfolder đợt chạy (mặc định `new`: tạo mới 1 subfolder theo giờ VN `gemini_YYYYMMDD_HHMMSS` để không ghi đè đợt cũ).",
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
        "--models",
        default=",".join(DEFAULT_MODELS),
        help="Chuỗi model ưu tiên + fallback, cách nhau bởi dấu phẩy (mặc định: gemini-3.5-flash-lite,gemini-3.1-flash-lite).",
    )
    parser.add_argument(
        "--rpm",
        type=float,
        default=12.0,
        help="Giới hạn tốc độ gọi API tính theo request/phút (mặc định: 12.0 để an toàn dưới ngưỡng 15 RPM).",
    )
    parser.add_argument(
        "--locales",
        default=",".join(DEFAULT_TARGET_LOCALES),
        help="Các ngôn ngữ đối chiếu với vi (mặc định: en,ja,ko,zh,fr,de,es).",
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
        help="Số đoạn văn tối đa mỗi trang/bài đưa vào kiểm tra (mặc định: 0 = không giới hạn).",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=0,
        help="Số ký tự tối đa mỗi đoạn văn (mặc định: 0 = không cắt ngắn).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Chạy lại và ghi đè cả những mục đã có file .md báo cáo.",
    )
    return parser.parse_known_args()[0]


def main() -> int:
    args = parse_args()
    api_key = resolve_gemini_api_key()
    if not api_key:
        print("LỖI: Chưa thiết lập GEMINI_API_KEY (trong biến môi trường hoặc Colab Secrets).")
        return 1

    github_token = resolve_github_token(args.github_token)
    if not args.no_push and not github_token:
        print(
            "LỖI: Chưa có GitHub token để push báo cáo lên GitHub.\n"
            "Hãy truyền --github-token <TOKEN> hoặc đặt biến môi trường GITHUB_TOKEN / GH_TOKEN\n"
            "(hoặc thêm --no-push nếu chỉ muốn chạy thử local)."
        )
        return 1

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    target_locales = [
        loc.strip().lower()
        for loc in args.locales.split(",")
        if loc.strip() and loc.strip().lower() != SOURCE_LOCALE
    ]
    scopes = parse_scopes(args.scope)

    repo_dir = Path(args.repo_dir)

    # Clone TRƯỚC khi tạo output_dir: thư mục báo cáo nằm trong repo_dir, nếu tạo trước
    # thì `git clone` sẽ lỗi vì thư mục đích đã tồn tại và không rỗng.
    if not args.skip_pull:
        print("[1/2] Đang pull dữ liệu mới nhất từ GitHub...")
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

    auditor = GeminiAuditorClient(api_key=api_key, models=models, rpm=args.rpm)
    print(
        f"[2/2] Đợt chạy: `{args.reports_root}/{run_id}` | Phạm vi: {scopes} ({len(tasks)} mục) | "
        f"Ngôn ngữ: {len(target_locales)}/request | Models: {models} | "
        f"Rate limit: {args.rpm} RPM | Auto-push: {'OFF' if args.no_push else f'mỗi {args.push_every} mục'}"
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
        msg = f"chore(audit-gemini): {run_id} {reason} (+{unpushed} items, total {len(index_state)})"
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
                report = audit_i18n_section(sec, vi_flat, tgt_flats, target_locales, auditor)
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
                    auditor=auditor,
                    max_blocks=args.max_blocks,
                    max_chars_per_block=args.max_chars,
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
                "model": report["model"],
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
            write_index_markdown(output_dir, list(index_state.values()), models)

            processed += 1
            unpushed += 1
            dt = time.time() - t_start
            print(
                f"  [{i}/{len(tasks)}] [{cat}] {route_label} [{report['model']}] -> {len(report['issues'])} lỗi "
                f"(CRIT={c_crit}, HIGH={c_high}, MED={c_med}, LOW={c_low}) [{dt:.1f}s]"
            )

            if args.push_every > 0 and unpushed >= args.push_every:
                flush_git("checkpoint")
    except FatalGeminiConfigError as exc:
        print(f"\n❌ LỖI CẤU HÌNH GEMINI: {exc}")
        write_index_markdown(output_dir, list(index_state.values()), models)
        flush_git("save before config error")
        return 1
    except AllModelsExhaustedError as exc:
        print(f"\n⚠️ TẠM DỪNG DO HẾT QUOTA: {exc}")
        write_index_markdown(output_dir, list(index_state.values()), models)
        flush_git("checkpoint before quota pause")
        print(
            f"Đã lưu & push tiến độ ({processed} mục mới) vào `{args.reports_root}/{run_id}`.\n"
            f"Để chạy tiếp vào đúng thư mục này, chạy lại với: --run-id {run_id} (hoặc --run-id latest)"
        )
        return 2
    except KeyboardInterrupt:
        print("\n⚠️ Đã nhận tín hiệu dừng (Ctrl+C), đang lưu & push tiến độ hiện tại...")
        write_index_markdown(output_dir, list(index_state.values()), models)
        flush_git("checkpoint on interrupt")
        print(f"Để chạy tiếp vào đúng thư mục này, chạy lại với: --run-id {run_id} (hoặc --run-id latest)")
        return 130

    write_index_markdown(output_dir, list(index_state.values()), models)
    flush_git("completed batch")
    print(
        f"\nHoàn tất! Đã xử lý mới {processed} mục trong {time.time() - t0:.1f}s. "
        f"Số request theo model: {auditor.requests_by_model}. "
        f"Thư mục báo cáo: {output_dir.resolve()} (`{args.reports_root}/{run_id}`)"
    )
    return 0


if __name__ == "__main__":
    _rc = main()
    if "ipykernel" not in sys.modules:
        sys.exit(_rc)
