#!/usr/bin/env python3
"""Split articles in data/articles/by-slug/ into batches of 20 for parallel AGY Phase 3b review."""

import json
from pathlib import Path

DATA_DIR = Path("data/articles/by-slug")
OUT_FILE = Path("scripts/agy/batches.json")
BATCH_SIZE = 20


def main() -> None:
    files = []
    skipped_redirect = []
    for p in sorted(DATA_DIR.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        # Skip articles where all non-vi locales have 0 blocks (redirect/missing)
        has_trans = any(
            len(d.get("locales", {}).get(loc, {}).get("blocks", [])) > 0
            for loc in ("en", "ja", "ko", "zh", "fr", "de", "es")
        )
        if has_trans:
            files.append(p.name)
        else:
            skipped_redirect.append(p.name)

    batches = [files[i : i + BATCH_SIZE] for i in range(0, len(files), BATCH_SIZE)]
    OUT_FILE.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created {len(batches)} batches ({len(files)} articles, skipped {len(skipped_redirect)} redirect/empty)")


if __name__ == "__main__":
    main()
