#!/usr/bin/env python3
"""Merge all per-run audit-reports/agy_*/all-bugs/*.json into audit-reports/all-bugs/."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import REPO_ROOT

AUDIT_ROOT = REPO_ROOT / "audit-reports"
MERGED_DIR = AUDIT_ROOT / "all-bugs"


def discover_run_dirs() -> list[Path]:
    return sorted(
        p / "all-bugs"
        for p in AUDIT_ROOT.iterdir()
        if p.is_dir() and p.name.startswith("agy_") and (p / "all-bugs").is_dir()
    )


def merge_i18n(run_dirs: list[Path]) -> dict:
    by_key: dict[tuple[str, str], dict] = {}
    for rd in run_dirs:
        fp = rd / "i18n_issues.json"
        if not fp.exists():
            continue
        for it in json.loads(fp.read_text(encoding="utf-8")).get("issues", []):
            by_key[(it["locale"], it["key"])] = it
    items = list(by_key.values())
    return {
        "summary": {
            "total_issues": len(items),
            "by_severity": dict(Counter(x["severity"] for x in items)),
            "by_source_group": dict(sorted(Counter(x["source_group"] for x in items).items())),
            "by_error_type": dict(Counter(x["error_type"] for x in items)),
        },
        "issues": items,
    }


def merge_functional(run_dirs: list[Path]) -> dict:
    by_key: dict[tuple[str, str, str, str, str], dict] = {}
    for rd in run_dirs:
        fp = rd / "functional_issues.json"
        if not fp.exists():
            continue
        for it in json.loads(fp.read_text(encoding="utf-8")).get("issues", []):
            by_key[(it["locale"], it["page_slug"], it["field"], it.get("vi_text", ""), it.get("target_text", ""))] = it
    items = list(by_key.values())
    return {
        "summary": {
            "total_issues": len(items),
            "by_severity": dict(Counter(x["severity"] for x in items)),
            "by_page_slug": dict(sorted(Counter(x["page_slug"] for x in items).items())),
            "by_error_type": dict(Counter(x["error_type"] for x in items)),
        },
        "issues": items,
    }


def merge_articles_semantic(run_dirs: list[Path]) -> dict:
    articles: dict[str, dict] = {}
    seen: set[tuple[str, str, str, str]] = set()
    for rd in run_dirs:
        fp = rd / "articles_semantic_issues.json"
        if not fp.exists():
            continue
        for slug, a in json.loads(fp.read_text(encoding="utf-8")).get("articles", {}).items():
            entry = articles.setdefault(slug, {"route": a.get("route", ""), "vi_title": a.get("vi_title", ""), "issues": []})
            for it in a.get("issues", []):
                k = (slug, it["locale"], it["field"], it.get("target_text", ""))
                if k not in seen:
                    seen.add(k)
                    entry["issues"].append(it)
    all_its = [it for a in articles.values() for it in a["issues"]]
    return {
        "summary": {
            "articles_with_issues": len(articles),
            "total_issues": len(all_its),
            "by_severity": dict(Counter(x["severity"] for x in all_its)),
        },
        "articles": articles,
    }


def merge_recommendations(run_dirs: list[Path]) -> dict:
    grouped: dict[tuple[str, str, str], dict] = {}
    structural: list[dict] = []
    seen_struct: set[tuple[str, str, str]] = set()
    for rd in run_dirs:
        fp = rd / "recommendation_cards_issues.json"
        if not fp.exists():
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))
        for it in d.get("issues", []):
            k = (it["locale"], it["vi_text"], it["target_text"])
            if k not in grouped:
                grouped[k] = dict(it)
                grouped[k]["routes"] = list(it.get("routes", []))
            else:
                existing_routes = set(grouped[k].get("routes", []))
                for rt in it.get("routes", []):
                    if rt not in existing_routes:
                        grouped[k]["routes"].append(rt)
                        existing_routes.add(rt)
                grouped[k]["repeat_count"] = len(grouped[k]["routes"])
        for st in d.get("structural_mismatches", []):
            sk = (st.get("slug", ""), st.get("locale", ""), st.get("field", ""))
            if sk not in seen_struct:
                seen_struct.add(sk)
                structural.append(st)
    items = list(grouped.values())
    out = {
        "summary": {
            "total_issues": len(items),
            "unique_issues": len(items),
            "structural_mismatches_separated": len(structural),
            "by_severity": dict(Counter(x["severity"] for x in items)),
        },
        "issues": items,
    }
    if structural:
        out["structural_mismatches"] = structural
    return out


def merge_hard_check(run_dirs: list[Path]) -> dict:
    groups = ("redirect_missing", "untranslated_body", "missing_metadata_only", "partial_untranslated")
    merged: dict[str, dict[str, dict]] = {g: {} for g in groups}
    for rd in run_dirs:
        fp = rd / "articles_hard_check.json"
        if not fp.exists():
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))
        for g in groups:
            for row in d.get(g, []):
                rt = row["route"]
                if rt not in merged[g]:
                    merged[g][rt] = dict(row)
                else:
                    if "locales" in row and "locales" in merged[g][rt]:
                        merged[g][rt]["locales"] = sorted(set(merged[g][rt]["locales"]) | set(row["locales"]))
                    elif "details" in row and "details" in merged[g][rt]:
                        if row["details"] not in merged[g][rt]["details"]:
                            merged[g][rt]["details"] += f", {row['details']}"
    out_lists = {g: list(merged[g].values()) for g in groups}
    return {
        "summary": {g: len(out_lists[g]) for g in groups},
        **out_lists,
    }


def merge_hardcoded_js(run_dirs: list[Path]) -> dict | None:
    by_text: dict[str, dict] = {}
    for rd in run_dirs:
        fp = rd / "hardcoded_js_issues.json"
        if not fp.exists():
            continue
        for it in json.loads(fp.read_text(encoding="utf-8")).get("unique_strings", []):
            by_text[it["text"]] = it
    if not by_text:
        return None
    items = list(by_text.values())
    return {
        "summary": {
            "total_unique_strings": len(items),
            "by_priority": dict(Counter(x.get("priority", "") for x in items)),
        },
        "unique_strings": items,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge all agy_*/all-bugs/ into audit-reports/all-bugs/.")
    parser.add_argument("--dry-run", action="store_true", help="Print summary without writing files")
    args = parser.parse_args()

    run_dirs = discover_run_dirs()
    print("Found run folders:", [str(p.parent.name) for p in run_dirs])

    i18n_out = merge_i18n(run_dirs)
    func_out = merge_functional(run_dirs)
    sem_out = merge_articles_semantic(run_dirs)
    rec_out = merge_recommendations(run_dirs)
    hc_out = merge_hard_check(run_dirs)
    js_out = merge_hardcoded_js(run_dirs)

    print(f"  i18n_issues.json: {i18n_out['summary']['total_issues']}")
    print(f"  functional_issues.json: {func_out['summary']['total_issues']}")
    print(f"  articles_semantic_issues.json: {sem_out['summary']['total_issues']} ({sem_out['summary']['articles_with_issues']} articles)")
    print(f"  recommendation_cards_issues.json: {rec_out['summary']['total_issues']}")
    print(f"  articles_hard_check.json: {hc_out['summary']}")
    if js_out:
        print(f"  hardcoded_js_issues.json: {js_out['summary']['total_unique_strings']}")

    if args.dry_run:
        return

    MERGED_DIR.mkdir(parents=True, exist_ok=True)
    (MERGED_DIR / "i18n_issues.json").write_text(json.dumps(i18n_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (MERGED_DIR / "functional_issues.json").write_text(json.dumps(func_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (MERGED_DIR / "articles_semantic_issues.json").write_text(json.dumps(sem_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (MERGED_DIR / "recommendation_cards_issues.json").write_text(json.dumps(rec_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (MERGED_DIR / "articles_hard_check.json").write_text(json.dumps(hc_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if js_out:
        (MERGED_DIR / "hardcoded_js_issues.json").write_text(json.dumps(js_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Merged all-bugs written to {MERGED_DIR}")


if __name__ == "__main__":
    main()
