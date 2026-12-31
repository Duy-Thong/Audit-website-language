#!/usr/bin/env python3
"""Validate clean-data/ completeness and readiness for DB import."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ALL_LOCALES, REPO_ROOT, SOURCE_LOCALE, TARGET_LOCALES

CLEAN_DIR = REPO_ROOT / "clean-data"


def _flatten_keys(obj: dict, prefix: str = "") -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in obj.items():
        p = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            out.update(_flatten_keys(v, p))
        else:
            out[p] = "" if v is None else str(v)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Validate clean-data/ for DB readiness.")
    ap.add_argument("--dir", default=str(CLEAN_DIR), help="Path to clean-data directory")
    args = ap.parse_args()

    cdir = Path(args.dir)
    errors: list[str] = []

    # 1. Validate i18n
    vi_i18n = json.loads((cdir / "i18n" / f"{SOURCE_LOCALE}.json").read_text(encoding="utf-8"))
    vi_flat = _flatten_keys(vi_i18n)
    i18n_missing_cnt = 0
    for loc in TARGET_LOCALES:
        p = cdir / "i18n" / f"{loc}.json"
        if not p.exists():
            errors.append(f"i18n missing file: {loc}.json")
            continue
        loc_flat = _flatten_keys(json.loads(p.read_text(encoding="utf-8")))
        miss = [k for k, v in vi_flat.items() if k not in loc_flat or (v and not loc_flat[k])]
        i18n_missing_cnt += len(miss)

    # 2. Validate functional & articles
    func_files = sorted((cdir / "functional").glob("*.json"))
    art_files = sorted((cdir / "articles").glob("*.json"))
    missing_loc_pairs = 0
    empty_block_pairs = 0
    identical_vi_pairs = 0

    for group, files in (("functional", func_files), ("articles", art_files)):
        for fp in files:
            d = json.loads(fp.read_text(encoding="utf-8"))
            locs = d.get("locales", {})
            vi_obj = locs.get(SOURCE_LOCALE, {})
            vi_blocks = vi_obj.get("blocks", [])
            for loc in ALL_LOCALES:
                if loc not in locs:
                    missing_loc_pairs += 1
                    continue
                obj = locs[loc]
                for req in ("title", "description", "h1", "headings", "blocks"):
                    if req not in obj:
                        errors.append(f"{group}/{fp.name} [{loc}] missing field {req}")
                if loc == SOURCE_LOCALE:
                    continue
                if vi_blocks and not obj.get("blocks"):
                    empty_block_pairs += 1
                else:
                    vi_long = [b for b in vi_blocks if len(b) > 20]
                    vi_set = set(vi_long)
                    common = [b for b in obj.get("blocks", []) if len(b) > 20 and b in vi_set]
                    if (
                        (vi_long and (len(common) >= max(1, len(vi_long) * 0.5) or sum(1 for b in common if len(b) > 40) >= 3))
                        or (len(vi_obj.get("title", "")) > 15 and obj.get("title") == vi_obj.get("title"))
                        or (len(vi_obj.get("h1", "")) > 15 and obj.get("h1") == vi_obj.get("h1"))
                    ):
                        identical_vi_pairs += 1

    print(
        f"clean-data check: i18n_missing_keys={i18n_missing_cnt}, "
        f"functional={len(func_files)}, articles={len(art_files)}, "
        f"missing_locale_pairs={missing_loc_pairs}, empty_block_pairs={empty_block_pairs}, "
        f"identical_to_vi_pairs={identical_vi_pairs}, schema_errors={len(errors)}"
    )
    if errors:
        for e in errors[:20]:
            print("  ERR:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
