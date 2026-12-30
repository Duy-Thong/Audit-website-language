#!/usr/bin/env python3
"""Import Phase 3b Excel results from Gemini Web into agy_<run_id>/all-bugs/articles_semantic_issues.json."""

import argparse
import datetime
import json
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import BUGS_DIR, REVIEW_STATE_FILE


def read_xlsx_sheets(xlsx_path: Path) -> dict[str, list[list[str]]]:
    ns = {
        "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    }
    sheets: dict[str, list[list[str]]] = {}
    with zipfile.ZipFile(xlsx_path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            ss = [
                "".join(t.text or "" for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"))
                for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("main:si", ns)
            ]
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sh in wb.findall(".//main:sheet", ns):
            name = sh.attrib["name"]
            rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            target = rmap[rid].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            sroot = ET.fromstring(z.read(target))
            rows = []
            for r in sroot.findall(".//main:sheetData/main:row", ns):
                vals = []
                for c in r.findall("main:c", ns):
                    t = c.attrib.get("t")
                    v = c.find("main:v", ns)
                    if t == "inlineStr":
                        is_el = c.find("main:is", ns)
                        vals.append(
                            "".join(x.text or "" for x in is_el.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"))
                            if is_el is not None
                            else ""
                        )
                    elif v is not None and v.text is not None:
                        vals.append(ss[int(v.text)] if t == "s" else v.text)
                    else:
                        vals.append("")
                rows.append(vals)
            sheets[name] = rows
    return sheets


def main() -> None:
    parser = argparse.ArgumentParser(description="Import Gemini Web Phase 3b Excel into articles_semantic_issues.json.")
    parser.add_argument("xlsx", type=Path, help="Path to the .xlsx file from Gemini Web")
    parser.add_argument("--out-dir", type=Path, default=BUGS_DIR, help="Target all-bugs/ directory")
    args = parser.parse_args()

    sheets = read_xlsx_sheets(args.xlsx)
    if "Articles_Semantic_Issues" not in sheets or "Review_Coverage" not in sheets:
        print("ERROR: Excel must contain 'Articles_Semantic_Issues' and 'Review_Coverage' sheets.")
        sys.exit(1)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    out_path = args.out_dir / "articles_semantic_issues.json"
    existing = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {"summary": {}, "articles": {}}
    articles = existing.get("articles", {})
    seen = {(slug, it["locale"], it["field"], it["target_text"]) for slug, a in articles.items() for it in a.get("issues", [])}

    issue_rows = sheets["Articles_Semantic_Issues"]
    hdr = issue_rows[0]
    idx = {h.strip(): i for i, h in enumerate(hdr)}
    required_cols = ("Slug", "Route", "VI Title", "Locale", "Severity", "Error Type", "Field", "VI Text", "Target Text", "Reason", "Suggestion")
    missing_cols = [c for c in required_cols if c not in idx]
    if missing_cols:
        print(f"ERROR: Missing columns in Articles_Semantic_Issues: {missing_cols}")
        sys.exit(1)

    added = 0
    for r in issue_rows[1:]:
        if len(r) <= idx["Suggestion"]:
            continue
        slug = r[idx["Slug"]].strip()
        if not slug:
            continue
        route = r[idx["Route"]].strip()
        vi_title = r[idx["VI Title"]].strip()
        fld = r[idx["Field"]].strip()
        if fld.startswith("b["):
            fld = "blocks[" + fld[2:]
        elif fld.startswith("h["):
            fld = "headings[" + fld[2:]
        item = {
            "locale": r[idx["Locale"]].strip(),
            "field": fld,
            "vi_text": r[idx["VI Text"]].strip(),
            "target_text": r[idx["Target Text"]].strip(),
            "severity": r[idx["Severity"]].strip(),
            "error_type": r[idx["Error Type"]].strip(),
            "reason": r[idx["Reason"]].strip(),
            "suggestion": r[idx["Suggestion"]].strip(),
        }
        entry = articles.setdefault(slug, {"route": route, "vi_title": vi_title, "issues": []})
        k = (slug, item["locale"], item["field"], item["target_text"])
        if k not in seen:
            seen.add(k)
            entry["issues"].append(item)
            added += 1

    all_its = [it for a in articles.values() for it in a["issues"]]
    out_obj = {
        "summary": {
            "articles_with_issues": len(articles),
            "total_issues": len(all_its),
            "by_severity": dict(Counter(x["severity"] for x in all_its)),
        },
        "articles": dict(sorted(articles.items())),
    }
    out_path.write_text(json.dumps(out_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Added {added} new issues. Total in {out_path}: {len(all_its)} across {len(articles)} articles.")

    # Update review_state.json from Review_Coverage
    cov_rows = sheets["Review_Coverage"]
    chdr = cov_rows[0]
    cidx = {h.strip(): i for i, h in enumerate(chdr)}
    if "Slug" not in cidx or "Reviewed Locales" not in cidx:
        print("ERROR: Review_Coverage must contain 'Slug' and 'Reviewed Locales' columns.")
        sys.exit(1)

    state = json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8")) if REVIEW_STATE_FILE.exists() else {"i18n": {"reviewed_locales": []}, "functional": {}, "articles": {}}
    art_state = state.setdefault("articles", {})
    today = datetime.date.today().isoformat()

    marked = 0
    for r in cov_rows[1:]:
        if len(r) <= cidx["Reviewed Locales"]:
            continue
        slug = r[cidx["Slug"]].strip()
        if not slug:
            continue
        locs = [x.strip() for x in r[cidx["Reviewed Locales"]].split(",") if x.strip()]
        cur = set(art_state.get(slug, {}).get("reviewed_locales", []))
        cur.update(locs)
        art_state[slug] = {"reviewed_locales": sorted(cur), "last_reviewed": today}
        marked += 1

    REVIEW_STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {REVIEW_STATE_FILE} for {marked} articles.")


if __name__ == "__main__":
    main()
