#!/usr/bin/env python3
"""Split articles into locale-aware batches for AGY review (skipping already-reviewed locales)."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR as DATA_DIR, BATCHES_FILE as OUT_FILE, REVIEW_STATE_FILE, TARGET_LOCALES

BATCH_SIZE = 20


def main() -> None:
    parser = argparse.ArgumentParser(description="Create locale-aware Phase 3b review batches.")
    parser.add_argument(
        "--only-new",
        action="store_true",
        help="Include only (article, locale) pairs not yet marked reviewed in review_state.json",
    )
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE, help="Items per batch (default 20)")
    args = parser.parse_args()

    art_state = {}
    if args.only_new and REVIEW_STATE_FILE.exists():
        art_state = json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8")).get("articles", {})

    items = []
    skipped_redirect = 0
    skipped_done = 0

    for p in sorted(DATA_DIR.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        trans_locs = [
            loc for loc in TARGET_LOCALES
            if len(d.get("locales", {}).get(loc, {}).get("blocks", [])) > 0
        ]
        if not trans_locs:
            skipped_redirect += 1
            continue

        if args.only_new:
            done_locs = set(art_state.get(p.stem, {}).get("reviewed_locales", []))
            target_locs = [loc for loc in trans_locs if loc not in done_locs]
            if not target_locs:
                skipped_done += 1
                continue
        else:
            target_locs = trans_locs

        items.append({"file": p.name, "locales": target_locs})

    batches = [items[i : i + args.batch_size] for i in range(0, len(items), args.batch_size)]
    OUT_FILE.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Created {len(batches)} batches ({len(items)} pending articles, "
        f"skipped {skipped_redirect} redirect/empty, {skipped_done} already reviewed)"
    )


if __name__ == "__main__":
    main()
