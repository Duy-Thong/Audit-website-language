#!/usr/bin/env python3
"""Mark reviewed (article, locales), functional, or i18n locales in review_state.json."""

import argparse
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import BATCHES_FILE, REVIEW_STATE_FILE


def main() -> None:
    parser = argparse.ArgumentParser(description="Update review_state.json after completing review batches.")
    parser.add_argument("--from-batches", action="store_true", help="Mark all (file, locales) in batches.json as reviewed")
    parser.add_argument("--i18n-locales", nargs="*", help="Mark these locales as reviewed for i18n")
    parser.add_argument("--func-page", help="Functional page slug to mark")
    parser.add_argument("--func-locales", nargs="*", help="Locales reviewed for --func-page")
    args = parser.parse_args()

    state = (
        json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8"))
        if REVIEW_STATE_FILE.exists()
        else {"i18n": {"reviewed_locales": []}, "functional": {}, "articles": {}}
    )
    today = datetime.date.today().isoformat()

    if args.from_batches and BATCHES_FILE.exists():
        batches = json.loads(BATCHES_FILE.read_text(encoding="utf-8"))
        art_state = state.setdefault("articles", {})
        count = 0
        for batch in batches:
            for entry in batch:
                slug = entry["file"][:-5] if entry["file"].endswith(".json") else entry["file"]
                locs = entry.get("locales", [])
                cur = set(art_state.get(slug, {}).get("reviewed_locales", []))
                cur.update(locs)
                art_state[slug] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
                count += 1
        print(f"Marked {count} articles in review_state.json")

    if args.i18n_locales:
        cur = set(state.setdefault("i18n", {}).get("reviewed_locales", []))
        cur.update(args.i18n_locales)
        state["i18n"] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
        print(f"Marked i18n locales: {args.i18n_locales}")

    if args.func_page and args.func_locales:
        f_state = state.setdefault("functional", {})
        cur = set(f_state.get(args.func_page, {}).get("reviewed_locales", []))
        cur.update(args.func_locales)
        f_state[args.func_page] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
        print(f"Marked functional {args.func_page} locales: {args.func_locales}")

    REVIEW_STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
