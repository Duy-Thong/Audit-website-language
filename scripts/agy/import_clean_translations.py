#!/usr/bin/env python3
"""Import clean translations from Excel (Clean_Translations sheet) directly into clean-data/articles/."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import REPO_ROOT, REVIEW_STATE_FILE
from agy.import_excel_results import read_xlsx_sheets

CLEAN_ARTICLES_DIR = REPO_ROOT / "clean-data" / "articles"
INDEX_FIELD_RE = re.compile(r"^(headings|blocks)\[(\d+)\]$")
SCALAR_FIELDS = ("title", "description", "h1")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Import Clean_Translations Excel directly into clean-data/articles/<slug>.json."
    )
    parser.add_argument("xlsx", type=Path, help="Path to the .xlsx file containing Clean_Translations sheet")
    parser.add_argument("--articles-dir", type=Path, default=CLEAN_ARTICLES_DIR, help="Target clean-data/articles/ dir")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying files")
    args = parser.parse_args()

    sheets = read_xlsx_sheets(args.xlsx)
    if "Clean_Translations" not in sheets:
        print("ERROR: Excel must contain 'Clean_Translations' sheet.")
        sys.exit(1)

    rows = sheets["Clean_Translations"]
    if not rows:
        print("ERROR: 'Clean_Translations' sheet is empty.")
        sys.exit(1)

    hdr = [h.strip() for h in rows[0]]
    idx = {h: i for i, h in enumerate(hdr)}
    required = ("Slug", "Locale", "Field", "Clean Translation")
    missing = [c for c in required if c not in idx]
    if missing:
        print(f"ERROR: Missing required columns in Clean_Translations: {missing}")
        sys.exit(1)

    # Group updates: by_slug[slug][locale] = {"scalars": {...}, "headings": {i: (vi, val)}, "blocks": {i: (vi, val)}, "by_vi": {vi: val}}
    by_slug: dict[str, dict[str, dict]] = {}
    skipped_rows = 0
    has_vi_col = "VI Text" in idx
    for r in rows[1:]:
        if len(r) <= max(idx[c] for c in required):
            continue
        slug = r[idx["Slug"]].strip()
        loc = r[idx["Locale"]].strip()
        field = r[idx["Field"]].strip()
        val = r[idx["Clean Translation"]].strip()
        vi_txt = r[idx["VI Text"]].strip() if has_vi_col and len(r) > idx["VI Text"] else ""
        if not slug or not loc or not field or not val:
            skipped_rows += 1
            continue

        bucket = by_slug.setdefault(slug, {}).setdefault(
            loc, {"scalars": {}, "headings": {}, "blocks": {}, "by_vi": {}}
        )
        if vi_txt:
            bucket["by_vi"][vi_txt] = val
        if field in SCALAR_FIELDS:
            bucket["scalars"][field] = val
        else:
            m = INDEX_FIELD_RE.match(field)
            if not m:
                print(f"WARN: Unrecognized Field '{field}' for {slug} [{loc}], skipping.")
                skipped_rows += 1
                continue
            arr_name, arr_idx = m.group(1), int(m.group(2))
            bucket[arr_name][arr_idx] = val

    updated_files = 0
    updated_pairs = 0
    updated_fields = 0
    missing_files = []

    for slug, loc_map in sorted(by_slug.items()):
        fp = args.articles_dir / f"{slug}.json"
        if not fp.exists():
            missing_files.append(slug)
            continue

        data = json.loads(fp.read_text(encoding="utf-8"))
        locales_obj = data.setdefault("locales", {})
        vi_obj = locales_obj.get("vi", {})
        file_changed = False

        for loc, patch in loc_map.items():
            loc_obj = locales_obj.setdefault(
                loc, {"title": "", "description": "", "h1": "", "headings": [], "blocks": []}
            )
            by_vi = patch["by_vi"]
            for sf, sval in patch["scalars"].items():
                if loc_obj.get(sf) != sval:
                    loc_obj[sf] = sval
                    updated_fields += 1
                    file_changed = True

            for arr_name in ("headings", "blocks"):
                arr_patch: dict[int, str] = patch[arr_name]
                vi_arr = vi_obj.get(arr_name, [])
                # Prefer exact VI Text alignment against current locales.vi if all vi_arr items are in by_vi
                if by_vi and vi_arr and all(v in by_vi for v in vi_arr):
                    new_arr = [by_vi[v] for v in vi_arr]
                elif arr_patch:
                    cur_arr = list(loc_obj.get(arr_name) or [])
                    max_idx = max(arr_patch.keys())
                    if set(arr_patch.keys()) == set(range(max_idx + 1)) and (not vi_arr or len(vi_arr) == max_idx + 1):
                        new_arr = [arr_patch[i] for i in range(max_idx + 1)]
                    else:
                        if len(cur_arr) <= max_idx:
                            cur_arr.extend([""] * (max_idx + 1 - len(cur_arr)))
                        for i, aval in arr_patch.items():
                            cur_arr[i] = aval
                        new_arr = cur_arr
                else:
                    continue

                if loc_obj.get(arr_name) != new_arr:
                    loc_obj[arr_name] = new_arr
                    updated_fields += len(new_arr)
                    file_changed = True

            updated_pairs += 1

        if file_changed:
            updated_files += 1
            if not args.dry_run:
                fp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Update review_state.json
    state = (
        json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8"))
        if REVIEW_STATE_FILE.exists()
        else {"i18n": {"reviewed_locales": []}, "functional": {}, "articles": {}}
    )
    art_state = state.setdefault("articles", {})
    today = datetime.date.today().isoformat()
    marked = 0

    if "Review_Coverage" in sheets and len(sheets["Review_Coverage"]) > 1:
        cov_rows = sheets["Review_Coverage"]
        chdr = [h.strip() for h in cov_rows[0]]
        cidx = {h: i for i, h in enumerate(chdr)}
        loc_col = "Translated Locales" if "Translated Locales" in cidx else "Reviewed Locales"
        if "Slug" in cidx and loc_col in cidx:
            for r in cov_rows[1:]:
                if len(r) <= cidx[loc_col]:
                    continue
                slug = r[cidx["Slug"]].strip()
                if not slug:
                    continue
                locs = [x.strip() for x in r[cidx[loc_col]].split(",") if x.strip()]
                cur = set(art_state.get(slug, {}).get("reviewed_locales", []))
                cur.update(locs)
                art_state[slug] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
                marked += 1
    else:
        for slug, loc_map in by_slug.items():
            cur = set(art_state.get(slug, {}).get("reviewed_locales", []))
            cur.update(loc_map.keys())
            art_state[slug] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
            marked += 1

    if not args.dry_run:
        REVIEW_STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    prefix = "[DRY-RUN] " if args.dry_run else ""
    print(
        f"{prefix}Imported {updated_fields} fields across {updated_pairs} article-locale pairs "
        f"({updated_files} files modified, {skipped_rows} rows skipped)."
    )
    print(f"{prefix}Updated review_state.json for {marked} articles.")
    if missing_files:
        print(f"WARN: {len(missing_files)} slugs not found in {args.articles_dir}: {missing_files[:10]}")


if __name__ == "__main__":
    main()
