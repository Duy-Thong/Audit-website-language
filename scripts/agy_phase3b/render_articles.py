#!/usr/bin/env python3
"""Render Phase 3b semantic audit results into audit-reports/agy_20261229_152226/articles/*.md and update INDEX.md."""

import json
from pathlib import Path

BASE_SITE_URL = "https://v3-deepculture.vercel.app"
OUT_DIR = Path("audit-reports/agy_20261229_152226")
ART_DIR = OUT_DIR / "articles"
DATA_DIR = Path("data/articles/by-slug")
LOCALES = ["en", "ja", "ko", "zh", "fr", "de", "es"]
LOCALE_NAMES = {
    "en": "English",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "zh": "Chinese Simplified (中文)",
    "fr": "French (Français)",
    "de": "German (Deutsch)",
    "es": "Spanish (Español)",
}
SEV_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "OK": 4}
SEV_BADGE = {"CRITICAL": "🔴 CRITICAL", "HIGH": "🟠 HIGH", "MEDIUM": "🟡 MEDIUM", "LOW": "🔵 LOW", "OK": "🟢 OK"}


def esc(text: str, max_len: int = 240) -> str:
    s = " ".join((text or "").split())
    if len(s) > max_len:
        s = s[: max_len - 3] + "..."
    return s.replace("|", "\\|")


def render_all(results_by_slug: dict[str, list[dict]], reviewed_count: int, wave_label: str) -> None:
    ART_DIR.mkdir(parents=True, exist_ok=True)
    summary_rows = []
    for raw_slug, items in sorted(results_by_slug.items()):
        slug = raw_slug[:-5] if raw_slug.endswith(".json") else raw_slug
        if not items:
            continue
        data_file = DATA_DIR / f"{slug}.json"
        if data_file.exists():
            src = json.loads(data_file.read_text(encoding="utf-8"))
            route = src.get("route", "/" + slug.replace("__", "/"))
            vi_title = " ".join((src.get("locales", {}).get("vi", {}).get("title") or "").split())
        else:
            route = "/" + slug.replace("__", "/")
            vi_title = slug

        items_sorted = sorted(items, key=lambda x: (SEV_RANK.get(x["severity"], 9), x["locale"], x["field"]))
        counts_by_loc = {loc: {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0} for loc in LOCALES}
        for it in items_sorted:
            loc = it["locale"]
            if loc in counts_by_loc:
                counts_by_loc[loc][it["severity"]] += 1

        lines = [
            f"# Báo cáo Audit Ngữ Nghĩa Bài Viết — `{route}`",
            "",
            f"- **Route:** `{route}`",
            f"- **URL gốc:** {BASE_SITE_URL}/vi{route}",
            f"- **Nguồn dữ liệu:** `data/articles/by-slug/{slug}.json`",
            "- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)",
            "",
            "## Tổng quan theo ngôn ngữ",
            "",
            "| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |",
            "|---|---|---|---:|---:|---:|---:|",
        ]
        for loc in LOCALES:
            c = counts_by_loc[loc]
            tot = sum(c.values())
            max_s = "OK"
            for s in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
                if c[s] > 0:
                    max_s = s
                    break
            u = f"{BASE_SITE_URL}/{loc}{route}"
            lines.append(
                f"| `{loc}` ({LOCALE_NAMES[loc]}) | {u} | {SEV_BADGE[max_s]} | {tot} | {c['HIGH']} | {c['MEDIUM']} | {c['LOW']} |"
            )
        lines.extend([
            "",
            "## Chi tiết lỗi ngữ nghĩa & thuật ngữ",
            "",
            "| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |",
            "|---|---|---|---|---|---|---|",
        ])
        for it in items_sorted:
            fix = f"{esc(it['reason'], 180)} **→ Gợi ý:** {esc(it['suggestion'], 220)}"
            lines.append(
                f"| `{it['locale']}` | {SEV_BADGE[it['severity']]} | `{it['field']}` | {esc(it['vi_text'])} | {esc(it['target_text'])} | `{it['error_type']}` | {fix} |"
            )
        (ART_DIR / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

        tot_h = sum(1 for x in items_sorted if x["severity"] == "HIGH")
        tot_m = sum(1 for x in items_sorted if x["severity"] == "MEDIUM")
        tot_l = sum(1 for x in items_sorted if x["severity"] == "LOW")
        summary_rows.append((slug, route, vi_title, len(items_sorted), tot_h, tot_m, tot_l))

    # Write articles_semantic_index.md
    sem_lines = [
        f"# Báo cáo Review Ngữ Nghĩa Bài Viết (Giai đoạn 3b — {wave_label})",
        "",
        f"- **Tiến độ đã rà soát:** `{reviewed_count}/667` bài viết có bản dịch (7 ngôn ngữ/bài)",
        f"- **Số bài có lỗi ngữ nghĩa/thuật ngữ:** `{len(summary_rows)}` bài",
        "",
        "| Bài viết (`route`) | Tổng lỗi | HIGH | MEDIUM | LOW | Chi tiết |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for slug, route, _, tot, h, m, l in sorted(summary_rows, key=lambda r: (-r[4], -r[3], r[1])):
        sem_lines.append(f"| `{route}` | {tot} | {h} | {m} | {l} | [articles/{slug}.md](articles/{slug}.md) |")

    tot_all = sum(r[3] for r in summary_rows)
    tot_h_all = sum(r[4] for r in summary_rows)
    tot_m_all = sum(r[5] for r in summary_rows)
    tot_l_all = sum(r[6] for r in summary_rows)
    sem_lines.append(f"| **Tổng cộng** | **{tot_all}** | **{tot_h_all}** | **{tot_m_all}** | **{tot_l_all}** | |")
    (OUT_DIR / "articles_semantic_index.md").write_text("\n".join(sem_lines) + "\n", encoding="utf-8")

    # Update INDEX.md
    idx_path = OUT_DIR / "INDEX.md"
    idx_text = idx_path.read_text(encoding="utf-8")
    marker3b = "\n---\n\n## Giai đoạn 3b"
    if marker3b in idx_text:
        idx_text = idx_text[:idx_text.index(marker3b)]
    p3b_lines = [
        "",
        "---",
        "",
        f"## Giai đoạn 3b: Review Ngữ Nghĩa Bài Viết ({wave_label}: `{reviewed_count}/667` bài)",
        "",
        "- **Danh mục chi tiết:** [articles_semantic_index.md](articles_semantic_index.md)",
        f"- **Số bài có lỗi ngữ nghĩa/thuật ngữ:** `{len(summary_rows)}` bài (`{tot_all}` lỗi: `{tot_h_all}` HIGH, `{tot_m_all}` MEDIUM, `{tot_l_all}` LOW)",
    ]
    idx_path.write_text(idx_text.rstrip() + "\n" + "\n".join(p3b_lines) + "\n", encoding="utf-8")
    print(f"Rendered {len(summary_rows)} article reports ({tot_all} issues) for {wave_label}")
