#!/usr/bin/env python3
"""Split articles in data/articles/by-slug/ into batches of 20 for parallel AGY Phase 3b review."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR as DATA_DIR, BATCHES_FILE as OUT_FILE, TARGET_LOCALES, WAVE_FILE

BATCH_SIZE = 20


def main() -> None:
    parser = argparse.ArgumentParser(description="Create Phase 3b review batches.")
    parser.add_argument("--only-new", action="store_true", help="Batch only articles not yet in wave_results.json")
    args = parser.parse_args()

    reviewed = set()
    if args.only_new and WAVE_FILE.exists():
        wave = json.loads(WAVE_FILE.read_text(encoding="utf-8"))
        reviewed = {k[:-5] if k.endswith(".json") else k for k in wave.keys()}

    files = []
    skipped_redirect = []
    skipped_reviewed = []
    for p in sorted(DATA_DIR.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        has_trans = any(
            len(d.get("locales", {}).get(loc, {}).get("blocks", [])) > 0
            for loc in TARGET_LOCALES
        )
        if not has_trans:
            skipped_redirect.append(p.name)
            continue
        if args.only_new and p.stem in reviewed:
            skipped_reviewed.append(p.name)
            continue
        files.append(p.name)

    batches = [files[i : i + BATCH_SIZE] for i in range(0, len(files), BATCH_SIZE)]
    OUT_FILE.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Created {len(batches)} batches ({len(files)} articles, "
        f"skipped {len(skipped_redirect)} redirect/empty, {len(skipped_reviewed)} already reviewed)"
    )


if __name__ == "__main__":
    main()
