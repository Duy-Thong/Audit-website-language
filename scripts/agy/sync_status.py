#!/usr/bin/env python3
"""Show which routes/pages are downloaded, extracted, and reviewed vs still pending."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import (
    ALL_LOCALES,
    ARTICLES_BY_SLUG_DIR,
    BUGS_DIR,
    DATA_DIR,
    FUNCTIONAL_BY_SLUG_DIR,
    MANIFEST_PATH,
    PAGES_DIR,
    ROUTES_PATH,
    TARGET_LOCALES,
    WAVE_FILE,
)


def route_to_html(locale: str, route: str) -> Path:
    if route == "/":
        return PAGES_DIR / locale / "index.html"
    return PAGES_DIR / locale / f"{route.lstrip('/')}.html"


def main() -> None:
    parser = argparse.ArgumentParser(description="Check download, extraction, and review status.")
    parser.add_argument("--save", action="store_true", help="Write status report to data/crawl_and_review_status.json")
    args = parser.parse_args()

    routes_data = json.loads(ROUTES_PATH.read_text(encoding="utf-8")) if ROUTES_PATH.exists() else {}
    all_routes = routes_data.get("all_routes", routes_data.get("routes", [])) if isinstance(routes_data, dict) else routes_data

    # 1. HTML download status per locale
    html_status = {}
    for loc in ALL_LOCALES:
        missing = [rt for rt in all_routes if not route_to_html(loc, rt).exists()]
        html_status[loc] = {
            "total_routes": len(all_routes),
            "downloaded": len(all_routes) - len(missing),
            "missing_count": len(missing),
            "missing_routes": missing[:20],
        }

    # 2. Manifest redirects / errors
    redirects = []
    errors = []
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        entries = manifest.get("pages", manifest) if isinstance(manifest, dict) else manifest
        if isinstance(entries, dict):
            for k, v in entries.items():
                if isinstance(v, dict):
                    if v.get("redirected_to") or v.get("final_url") and v.get("url") and v.get("final_url") != v.get("url"):
                        redirects.append(k)
                    if v.get("status", 200) >= 400:
                        errors.append(k)

    # 3. Articles extraction vs Phase 3a (articles_hard_check.json) & Phase 3b (wave_results.json)
    article_files = sorted(ARTICLES_BY_SLUG_DIR.glob("*.json"))
    wave = json.loads(WAVE_FILE.read_text(encoding="utf-8")) if WAVE_FILE.exists() else {}
    reviewed_slugs = {k[:-5] if k.endswith(".json") else k for k in wave.keys()}

    hard_check_routes = set()
    hc_path = BUGS_DIR / "articles_hard_check.json"
    if hc_path.exists():
        hc = json.loads(hc_path.read_text(encoding="utf-8"))
        for grp in ("redirect_missing", "untranslated_body"):
            for row in hc.get(grp, []):
                if row.get("route"):
                    hard_check_routes.add(row["route"])

    redirect_only_articles = []
    untranslated_hard_articles = []
    reviewed_articles = []
    pending_articles = []
    for p in article_files:
        slug = p.stem
        d = json.loads(p.read_text(encoding="utf-8"))
        route = d.get("route", "/" + slug.replace("__", "/"))
        has_trans = any(
            len(d.get("locales", {}).get(loc, {}).get("blocks", [])) > 0
            for loc in TARGET_LOCALES
        )
        if not has_trans:
            redirect_only_articles.append(slug)
        elif slug in reviewed_slugs:
            reviewed_articles.append(slug)
        elif route in hard_check_routes:
            untranslated_hard_articles.append(slug)
        else:
            pending_articles.append(slug)

    # 4. Functional pages
    func_files = [p.stem for p in sorted(FUNCTIONAL_BY_SLUG_DIR.glob("*.json"))]

    report = {
        "routes_total": len(all_routes),
        "html_by_locale": html_status,
        "manifest_redirects_count": len(redirects),
        "manifest_errors_count": len(errors),
        "articles": {
            "total_extracted": len(article_files),
            "redirect_or_empty": len(redirect_only_articles),
            "untranslated_in_hard_check": len(untranslated_hard_articles),
            "reviewed_in_wave_results": len(reviewed_articles),
            "pending_review_count": len(pending_articles),
            "pending_review_slugs": pending_articles,
        },
        "functional_pages_extracted": len(func_files),
    }

    print(f"=== DOWNLOAD & REVIEW STATUS ===")
    print(f"Routes in routes.json: {len(all_routes)}")
    for loc, st in html_status.items():
        print(f"  [{loc}] HTML downloaded: {st['downloaded']}/{st['total_routes']} (missing: {st['missing_count']})")
    print(
        f"Articles extracted: {len(article_files)} | Redirect/0-blocks: {len(redirect_only_articles)} | "
        f"Untranslated (3a): {len(untranslated_hard_articles)} | Reviewed (3b): {len(reviewed_articles)} | "
        f"Pending/New: {len(pending_articles)}"
    )
    if pending_articles:
        print("  Pending article slugs (first 20):", pending_articles[:20])
    print(f"Functional pages extracted: {len(func_files)}")

    if args.save:
        out_path = DATA_DIR / "crawl_and_review_status.json"
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Saved status report to {out_path}")


if __name__ == "__main__":
    main()
