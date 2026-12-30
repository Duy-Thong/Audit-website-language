#!/usr/bin/env python3
"""Show download, extraction, and locale-aware review status (what is done vs pending)."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import (
    ALL_LOCALES,
    ARTICLES_BY_SLUG_DIR,
    DATA_DIR,
    FUNCTIONAL_BY_SLUG_DIR,
    PAGES_DIR,
    REVIEW_STATE_FILE,
    ROUTES_PATH,
    TARGET_LOCALES,
)


def route_to_html(locale: str, route: str) -> Path:
    if route == "/":
        return PAGES_DIR / locale / "index.html"
    return PAGES_DIR / locale / f"{route.lstrip('/')}.html"


def main() -> None:
    parser = argparse.ArgumentParser(description="Check download, extraction, and locale-aware review status.")
    parser.add_argument("--save", action="store_true", help="Save status report to data/crawl_and_review_status.json")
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

    # 2. Load locale-aware review_state.json
    state = json.loads(REVIEW_STATE_FILE.read_text(encoding="utf-8")) if REVIEW_STATE_FILE.exists() else {}
    i18n_done = set(state.get("i18n", {}).get("reviewed_locales", []))
    i18n_pending = [loc for loc in TARGET_LOCALES if loc not in i18n_done]

    func_state = state.get("functional", {})
    func_pending = {}
    func_files = sorted(FUNCTIONAL_BY_SLUG_DIR.glob("*.json"))
    for p in func_files:
        done_locs = set(func_state.get(p.stem, {}).get("reviewed_locales", []))
        pend = [loc for loc in TARGET_LOCALES if loc not in done_locs]
        if pend:
            func_pending[p.stem] = pend

    art_state = state.get("articles", {})
    article_files = sorted(ARTICLES_BY_SLUG_DIR.glob("*.json"))
    articles_pending = []
    articles_fully_done = 0
    articles_redirect_only = 0

    for p in article_files:
        slug = p.stem
        d = json.loads(p.read_text(encoding="utf-8"))
        trans_locs = [
            loc for loc in TARGET_LOCALES
            if len(d.get("locales", {}).get(loc, {}).get("blocks", [])) > 0
        ]
        if not trans_locs:
            articles_redirect_only += 1
            continue
        done_locs = set(art_state.get(slug, {}).get("reviewed_locales", []))
        pend_locs = [loc for loc in trans_locs if loc not in done_locs]
        if pend_locs:
            articles_pending.append({"file": p.name, "slug": slug, "locales": pend_locs})
        else:
            articles_fully_done += 1

    report = {
        "routes_total": len(all_routes),
        "html_by_locale": html_status,
        "i18n_pending_locales": i18n_pending,
        "functional_pending": func_pending,
        "articles": {
            "total_extracted": len(article_files),
            "redirect_or_empty": articles_redirect_only,
            "fully_reviewed": articles_fully_done,
            "pending_count": len(articles_pending),
            "pending_items": articles_pending,
        },
    }

    print("=== DOWNLOAD & REVIEW STATUS ===")
    print(f"Routes in routes.json: {len(all_routes)}")
    for loc, st in html_status.items():
        print(f"  [{loc}] HTML downloaded: {st['downloaded']}/{st['total_routes']} (missing: {st['missing_count']})")
    print(f"i18n pending locales: {i18n_pending if i18n_pending else 'None (all done)'}")
    print(f"Functional pages ({len(func_files)}): pending={len(func_pending)}")
    if func_pending:
        for k, v in list(func_pending.items())[:10]:
            print(f"  {k}: {v}")
    print(
        f"Articles ({len(article_files)}): fully_reviewed={articles_fully_done} | "
        f"redirect/0-blocks={articles_redirect_only} | pending={len(articles_pending)}"
    )
    if articles_pending:
        for item in articles_pending[:10]:
            print(f"  {item['file']} -> pending locales: {item['locales']}")

    if args.save:
        out_path = DATA_DIR / "crawl_and_review_status.json"
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Saved status report to {out_path}")


if __name__ == "__main__":
    main()
