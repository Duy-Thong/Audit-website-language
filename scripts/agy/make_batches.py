#!/usr/bin/env python3
"""Split articles into locale-aware batches for AGY review (skipping reviewed & untranslated locales)."""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR as DATA_DIR, BATCHES_FILE as OUT_FILE, REVIEW_STATE_FILE, TARGET_LOCALES

BATCH_SIZE = 20
MARKERS = ("ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN")
VI_WORD_RE = re.compile(
    r"\b\w*[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]\w*\b",
    re.I,
)


def body_blocks(loc_data: dict) -> list[str]:
    blks = loc_data.get("blocks", [])
    for i, b in enumerate(blks):
        if any(m in b.upper() for m in MARKERS):
            return blks[:i]
    return blks


def is_untranslated_body(loc_data: dict, vi_blks_set: set[str]) -> bool:
    blks = body_blocks(loc_data)
    if not blks or loc_data.get("status") == "redirect":
        return True
    vi_hits = 0
    for b in blks:
        st = b.strip()
        if len(st) >= 15 and (st in vi_blks_set or len(VI_WORD_RE.findall(st)) >= 6):
            vi_hits += 1
    return vi_hits >= 5


def main() -> None:
    parser = argparse.ArgumentParser(description="Create locale-aware Phase 3b review batches.")
    parser.add_argument(
        "--only-new",
        action="store_true",
        help="Include only translated (article, locale) pairs not yet marked reviewed in review_state.json",
    )
    parser.add_argument(
        "--include-untranslated",
        action="store_true",
        help="Include locales flagged as untranslated (>=5 VI blocks) by Phase 3a",
    )
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE, help="Items per batch (default 20)")
    args = parser.parse_args()

    art_state = {}
    if args.only_new and REVIEW_STATE_FILE.exists():
        art_state = json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8")).get("articles", {})

    items = []
    skipped_untrans = 0
    skipped_done = 0
    total_pairs = 0

    for p in sorted(DATA_DIR.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        vi_blks = {b.strip() for b in body_blocks(d.get("locales", {}).get("vi", {})) if len(b.strip()) >= 15}
        done_locs = set(art_state.get(p.stem, {}).get("reviewed_locales", [])) if args.only_new else set()

        target_locs = []
        had_unreviewed = False
        for loc in TARGET_LOCALES:
            if loc in done_locs:
                continue
            had_unreviewed = True
            ld = d.get("locales", {}).get(loc, {})
            if not args.include_untranslated and is_untranslated_body(ld, vi_blks):
                continue
            if len(ld.get("blocks", [])) > 0:
                target_locs.append(loc)

        if not target_locs:
            if had_unreviewed:
                skipped_untrans += 1
            else:
                skipped_done += 1
            continue

        total_pairs += len(target_locs)
        items.append({"file": p.name, "locales": target_locs})

    batches = [items[i : i + args.batch_size] for i in range(0, len(items), args.batch_size)]
    OUT_FILE.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Created {len(batches)} batches ({len(items)} articles, {total_pairs} pairs; "
        f"skipped {skipped_untrans} untranslated/redirect, {skipped_done} already reviewed)"
    )


if __name__ == "__main__":
    main()
