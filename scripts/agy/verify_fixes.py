#!/usr/bin/env python3
"""Verify reported bugs in audit-reports/all-bugs/ against freshly crawled data/."""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR, FUNCTIONAL_BY_SLUG_DIR, I18N_DIR, REPO_ROOT

AUDIT_ROOT = REPO_ROOT / "audit-reports"
DEFAULT_BUGS_DIR = AUDIT_ROOT / "all-bugs"


def get_nested(d: dict, dot_key: str) -> str | None:
    cur = d
    for part in dot_key.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            return None
    return cur if isinstance(cur, str) else None


def get_field_value(loc_data: dict, field: str) -> str | None:
    if not loc_data:
        return None
    if field in ("title", "description", "h1"):
        return loc_data.get(field)
    m = re.match(r"^(blocks|headings)\[(\d+)\]$", field)
    if m:
        arr = loc_data.get(m.group(1), [])
        idx = int(m.group(2))
        return arr[idx] if idx < len(arr) else None
    return None


def is_still_present(old_target: str, current_val: str | None) -> bool:
    if current_val is None:
        return False
    cur = " ".join(current_val.split())
    old = " ".join((old_target or "").split())
    if not old:
        return False
    if old.endswith("..."):
        return cur.startswith(old[:-3])
    return old == cur or old in cur


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify fixes by comparing all-bugs/ against fresh data/.")
    parser.add_argument("--bugs-dir", type=Path, default=DEFAULT_BUGS_DIR, help="Path to all-bugs/ directory")
    args = parser.parse_args()

    bugs_dir = args.bugs_dir
    report: dict = {"bugs_dir": str(bugs_dir), "verified_at": datetime.datetime.now().isoformat(timespec="seconds"), "sections": {}}

    # 1. Verify i18n_issues.json
    i18n_path = bugs_dir / "i18n_issues.json"
    if i18n_path.exists():
        i18n_cache: dict[str, dict] = {}
        fixed, still_open = [], []
        for it in json.loads(i18n_path.read_text(encoding="utf-8")).get("issues", []):
            loc = it["locale"]
            if loc not in i18n_cache:
                fp = I18N_DIR / f"{loc}.json"
                i18n_cache[loc] = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}
            cur_val = get_nested(i18n_cache[loc], it["key"])
            if is_still_present(it["target_text"], cur_val):
                still_open.append({"locale": loc, "key": it["key"], "current": cur_val})
            else:
                fixed.append({"locale": loc, "key": it["key"], "current": cur_val})
        report["sections"]["i18n"] = {"fixed": len(fixed), "still_open": len(still_open), "open_samples": still_open[:30]}
        print(f"[i18n] fixed={len(fixed)} | still_open={len(still_open)}")

    # 2. Verify functional_issues.json
    func_path = bugs_dir / "functional_issues.json"
    if func_path.exists():
        func_cache: dict[str, dict] = {}
        fixed, still_open = [], []
        for it in json.loads(func_path.read_text(encoding="utf-8")).get("issues", []):
            pg = it["page_slug"]
            if pg not in func_cache:
                fp = FUNCTIONAL_BY_SLUG_DIR / f"{pg}.json"
                func_cache[pg] = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}
            loc_data = func_cache[pg].get("locales", {}).get(it["locale"], {})
            cur_val = get_field_value(loc_data, it["field"])
            if cur_val is not None:
                hit = is_still_present(it["target_text"], cur_val)
            else:
                joined = "\n".join(loc_data.get("blocks", []) + loc_data.get("headings", []))
                hit = is_still_present(it["target_text"], joined)
            if hit:
                still_open.append({"locale": it["locale"], "page_slug": pg, "field": it["field"]})
            else:
                fixed.append({"locale": it["locale"], "page_slug": pg, "field": it["field"]})
        report["sections"]["functional"] = {"fixed": len(fixed), "still_open": len(still_open), "open_samples": still_open[:30]}
        print(f"[functional] fixed={len(fixed)} | still_open={len(still_open)}")

    # 3. Verify articles_semantic_issues.json
    sem_path = bugs_dir / "articles_semantic_issues.json"
    if sem_path.exists():
        fixed, still_open = 0, 0
        open_samples = []
        for slug, a in json.loads(sem_path.read_text(encoding="utf-8")).get("articles", {}).items():
            fp = ARTICLES_BY_SLUG_DIR / f"{slug}.json"
            src = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}
            for it in a.get("issues", []):
                loc_data = src.get("locales", {}).get(it["locale"], {})
                cur_val = get_field_value(loc_data, it["field"])
                if cur_val is None:
                    joined = "\n".join(loc_data.get("blocks", []) + loc_data.get("headings", []))
                    hit = is_still_present(it["target_text"], joined)
                else:
                    hit = is_still_present(it["target_text"], cur_val)
                if hit:
                    still_open += 1
                    if len(open_samples) < 30:
                        open_samples.append({"slug": slug, "locale": it["locale"], "field": it["field"]})
                else:
                    fixed += 1
        report["sections"]["articles_semantic"] = {"fixed": fixed, "still_open": still_open, "open_samples": open_samples}
        print(f"[articles_semantic] fixed={fixed} | still_open={still_open}")

    out_path = AUDIT_ROOT / f"verification_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved verification report to {out_path}")


if __name__ == "__main__":
    main()
