#!/usr/bin/env python3
"""Separate recommendation-card issues from main article issues and deduplicate them."""

import glob
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR as DATA_DIR, WAVE_FILE
from render_articles import LOCALE_NAMES, LOCALES, OUT_DIR, SEV_BADGE, SEV_RANK, esc, render_all

MARKERS = ("ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN")


def load_cutoffs() -> tuple[dict[str, int], dict[str, int], dict[str, list[str]]]:
    cut_blocks: dict[str, int] = {}
    cut_headings: dict[str, int] = {}
    rec_texts: dict[str, list[str]] = {}

    for path in sorted(DATA_DIR.glob("*.json")):
        slug = path.stem
        data = json.loads(path.read_text(encoding="utf-8"))
        vi = data.get("locales", {}).get("vi", {})
        blocks = vi.get("blocks", [])
        headings = vi.get("headings", [])

        for i, b in enumerate(blocks):
            if any(m in b.upper() for m in MARKERS):
                cut_blocks[slug] = i
                rec_texts[slug] = [x.strip() for x in blocks[i:] if x.strip()]
                break

        for i, h in enumerate(headings):
            if any(m in h.upper() for m in MARKERS):
                cut_headings[slug] = i
                break

    return cut_blocks, cut_headings, rec_texts


def is_recommendation_issue(
    slug: str,
    issue: dict,
    cut_blocks: dict[str, int],
    cut_headings: dict[str, int],
    rec_texts: dict[str, list[str]],
) -> bool:
    fld = str(issue.get("field", ""))
    cb = cut_blocks.get(slug)
    ch = cut_headings.get(slug)

    b_indices = [int(x) for x in re.findall(r"blocks\[(\d+)", fld)]
    h_indices = [int(x) for x in re.findall(r"headings\[(\d+)", fld)]

    if cb is not None and b_indices and min(b_indices) >= cb:
        return True
    if ch is not None and h_indices and min(h_indices) >= ch:
        return True

    if not b_indices and not h_indices and ("blocks" in fld or "headings" in fld):
        vt = (issue.get("vi_text") or "").strip()
        if any(m in vt.upper() for m in MARKERS):
            return True
        rtexts = [rt for rt in rec_texts.get(slug, []) if len(rt) >= 4]
        hits = sum(1 for rt in rtexts if rt in vt)
        if hits >= 2:
            return True

    return False


def render_recommendations(rec_items: list[tuple[str, dict]]) -> tuple[int, int, int, int, int]:
    grouped: dict[tuple[str, str, str], dict] = {}
    for slug, it in rec_items:
        loc = it.get("locale", "")
        vt = " ".join((it.get("vi_text") or "").split())
        tt = " ".join((it.get("target_text") or "").split())
        key = (loc, vt, tt)
        if key not in grouped:
            grouped[key] = {
                "locale": loc,
                "vi_text": vt,
                "target_text": tt,
                "severity": it.get("severity", "MEDIUM"),
                "error_type": it.get("error_type", ""),
                "reason": it.get("reason", ""),
                "suggestion": it.get("suggestion", ""),
                "slugs": [],
            }
        else:
            # Keep highest severity
            if SEV_RANK.get(it.get("severity", "MEDIUM"), 9) < SEV_RANK.get(grouped[key]["severity"], 9):
                grouped[key]["severity"] = it.get("severity", "MEDIUM")
        if slug not in grouped[key]["slugs"]:
            grouped[key]["slugs"].append(slug)

    unique_rows = sorted(
        grouped.values(),
        key=lambda x: (SEV_RANK.get(x["severity"], 9), -len(x["slugs"]), x["locale"], x["vi_text"]),
    )

    tot_raw = len(rec_items)
    tot_unique = len(unique_rows)
    tot_h = sum(1 for x in unique_rows if x["severity"] == "HIGH")
    tot_m = sum(1 for x in unique_rows if x["severity"] == "MEDIUM")
    tot_l = sum(1 for x in unique_rows if x["severity"] == "LOW")

    lines = [
        "# Báo cáo Lỗi Ngữ Nghĩa Phần Thẻ Đề Xuất (Đã Gộp Trùng)",
        "",
        "Phần cuối của 578/668 bài viết có chứa cụm thẻ đề xuất (`ĐỊA ĐIỂM GẦN ĐÂY`, `CÁC ĐỊA ĐIỂM KHÁC`, `BÀI VIẾT LIÊN QUAN`) bị crawl vào `blocks`/`headings`.",
        "Các lỗi này đã được tách khỏi từng bài viết để tránh lặp và gộp duy nhất theo `(locale, tiếng Việt, bản dịch hiện tại)`.",
        "",
        f"- **Tổng số dòng lỗi gốc ở thẻ đề xuất:** `{tot_raw}` dòng",
        f"- **Sau khi gộp trùng (duy nhất):** `{tot_unique}` lỗi (`{tot_h}` HIGH, `{tot_m}` MEDIUM, `{tot_l}` LOW)",
        "",
        "| Locale | Mức độ | Số bài lặp | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa | Route mẫu |",
        "|---|---|---:|---|---|---|---|---|---|",
    ]

    for row in unique_rows:
        sample_routes = ", ".join(f"`/{s.replace('__', '/')}`" for s in row["slugs"][:3])
        if len(row["slugs"]) > 3:
            sample_routes += f" (+{len(row['slugs']) - 3})"
        lines.append(
            f"| `{row['locale']}` | {SEV_BADGE.get(row['severity'], row['severity'])} | {len(row['slugs'])} "
            f"| {esc(row['vi_text'])} | {esc(row['target_text'])} | `{row['error_type']}` "
            f"| {esc(row['reason'], 200)} | {esc(row['suggestion'], 200)} | {sample_routes} |"
        )

    (OUT_DIR / "recommendation_cards_semantic.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return tot_raw, tot_unique, tot_h, tot_m, tot_l


def main() -> None:
    cut_blocks, cut_headings, rec_texts = load_cutoffs()
    raw_results = json.loads(WAVE_FILE.read_text(encoding="utf-8"))

    main_results: dict[str, list[dict]] = {}
    rec_items: list[tuple[str, dict]] = []

    for raw_slug, issues in raw_results.items():
        slug = raw_slug[:-5] if raw_slug.endswith(".json") else raw_slug
        kept = []
        for it in issues:
            if is_recommendation_issue(slug, it, cut_blocks, cut_headings, rec_texts):
                rec_items.append((slug, it))
            else:
                kept.append(it)
        if kept:
            main_results[slug] = kept

    # Clean old articles/*.md so articles with 0 remaining issues are removed
    art_dir = OUT_DIR / "articles"
    if art_dir.exists():
        shutil.rmtree(art_dir)

    render_all(main_results, 667, "Hoàn thành 667/667 bài (đã tách thẻ đề xuất)")
    tot_raw, tot_unique, rec_h, rec_m, rec_l = render_recommendations(rec_items)

    # Append note & link to recommendation_cards_semantic.md in articles_semantic_index.md and INDEX.md
    sem_path = OUT_DIR / "articles_semantic_index.md"
    sem_text = sem_path.read_text(encoding="utf-8")
    note = (
        f"\n- **Lỗi phần thẻ đề xuất cuối trang (đã tách & gộp trùng):** "
        f"[recommendation_cards_semantic.md](recommendation_cards_semantic.md) "
        f"(`{tot_unique}` lỗi duy nhất từ `{tot_raw}` dòng lặp: `{rec_h}` HIGH, `{rec_m}` MEDIUM, `{rec_l}` LOW)\n"
    )
    sem_text = sem_text.replace(
        "\n| Bài viết (`route`)",
        note + "\n| Bài viết (`route`)",
        1,
    )
    sem_path.write_text(sem_text, encoding="utf-8")

    idx_path = OUT_DIR / "INDEX.md"
    idx_text = idx_path.read_text(encoding="utf-8")
    idx_text = idx_text.rstrip() + (
        f"\n- **Lỗi phần thẻ đề xuất cuối trang (đã tách & gộp trùng):** "
        f"[recommendation_cards_semantic.md](recommendation_cards_semantic.md) "
        f"(`{tot_unique}` lỗi duy nhất từ `{tot_raw}` dòng lặp: `{rec_h}` HIGH, `{rec_m}` MEDIUM, `{rec_l}` LOW)\n"
    )
    idx_path.write_text(idx_text, encoding="utf-8")

    # Save cleaned main wave_results too? Keep original or save separate
    Path("scripts/agy/wave_results_main.json").write_text(
        json.dumps(main_results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    main_total = sum(len(v) for v in main_results.values())
    print(f"Main articles with issues: {len(main_results)} ({main_total} issues)")
    print(f"Recommendation cards: {tot_raw} raw -> {tot_unique} unique ({rec_h}H / {rec_m}M / {rec_l}L)")


if __name__ == "__main__":
    main()
