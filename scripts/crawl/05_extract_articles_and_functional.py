#!/usr/bin/env python3
"""Extract clean article content (title, description, headings, paragraphs) from all downloaded HTML pages."""

import html as html_lib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ALL_LOCALES as LOCALES, ARTICLES_BY_SLUG_DIR, BASE_SITE_URL as BASE_URL, DATA_DIR, FUNCTIONAL_BY_SLUG_DIR as _FUNC_DIR, PAGES_DIR as _PAGES_DIR, REPO_ROOT, ROUTES_PATH as _ROUTES_PATH

ROOT_DIR = str(REPO_ROOT)
ROUTES_PATH = str(_ROUTES_PATH)
PAGES_DIR = str(_PAGES_DIR)
ARTICLES_DIR = str(DATA_DIR / "articles")
BY_LOCALE_DIR = str(DATA_DIR / "articles" / "by-locale")
BY_SLUG_DIR = str(ARTICLES_BY_SLUG_DIR)
FUNCTIONAL_BY_SLUG_DIR = str(_FUNC_DIR)


def route_to_filepath(locale: str, route: str) -> str:
    clean = route.lstrip("/")
    if not clean:
        return os.path.join(PAGES_DIR, locale, "index.html")
    return os.path.join(PAGES_DIR, locale, f"{clean}.html")


def _load_i18n_markers(locale: str) -> tuple[set[str], set[str], list[str], list[str]]:
    """Return (skip_headings, exact_tail_markers, prefix_tail_markers, suffix_tail_markers)."""
    skip_headings: set[str] = {"thông tin", "information"}
    exacts: set[str] = set()
    prefixes: list[str] = []
    suffixes: list[str] = []
    for loc in {locale, "vi"}:
        fp = DATA_DIR / "i18n" / f"{loc}.json"
        if not fp.exists():
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))
        vh = d.get("vanHoa", {}).get("detail", {})
        kc = d.get("keChuyen", {})
        intro_h = (vh.get("introPlaceHeading") or "").strip().lower()
        if intro_h:
            skip_headings.add(intro_h)
        for cand in (vh.get("nearbyHeading"), vh.get("relatedArticles"), kc.get("relatedArticlesHeading")):
            c = (cand or "").strip().lower()
            if c:
                exacts.add(c)
        emp = (vh.get("exploreMoreProvince") or "").strip()
        if "{province}" in emp:
            pre, suf = (x.strip().lower() for x in emp.split("{province}", 1))
            if len(pre) >= 4:
                prefixes.append(pre)
            if len(suf) >= 4:
                suffixes.append(suf)
    return skip_headings, exacts, prefixes, suffixes


def _is_tail_marker(txt: str, exacts: set[str], prefixes: list[str], suffixes: list[str]) -> bool:
    s = txt.strip().lower()
    return s in exacts or any(s.startswith(p) for p in prefixes) or any(s.endswith(sf) for sf in suffixes)


def extract_article(fpath: str, locale: str, route: str, is_article: bool = True, markers=None) -> dict:
    url = f"{BASE_URL}/{locale}" if route == "/" else f"{BASE_URL}/{locale}{route}"
    if not os.path.exists(fpath):
        return {"route": route, "url": url, "status": "missing"}

    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()

    if len(raw) < 500 and "Redirecting" in raw:
        return {"route": route, "url": url, "status": "redirect"}

    title_m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
    title = html_lib.unescape(title_m.group(1).strip()) if title_m else ""

    desc = ""
    head_m = re.search(r"<head\b[^>]*>(.*?)</head>", raw, re.I | re.S)
    head_html = head_m.group(1) if head_m else raw[:65536]
    for meta_m in re.finditer(r"<meta\b[^>]*>", head_html, re.I):
        tag = meta_m.group(0)
        if re.search(r'name=["\']description["\']', tag, re.I):
            cm = re.search(r'content=(["\'])(.*?)\1', tag, re.I | re.S)
            if cm:
                desc = html_lib.unescape(cm.group(2).strip())
                break

    main_m = re.search(r"<main\b[^>]*>(.*?)</main>", raw, re.S | re.I)
    body_html = main_m.group(1) if main_m else raw

    # Remove scripts, styles, svgs, noscript, and nav (breadcrumbs)
    body_html = re.sub(r"<(script|style|svg|noscript|nav)\b[^>]*>.*?</\1>", " ", body_html, flags=re.S | re.I)

    h1_m = re.search(r"<h1\b[^>]*>(.*?)</h1>", body_html, re.S | re.I)
    h1 = html_lib.unescape(re.sub(r"<[^>]+>", "", h1_m.group(1)).strip()) if h1_m else ""
    h1 = re.sub(r"\s+", " ", h1).strip()

    skip_headings, exacts, prefixes, suffixes = markers or (set(), set(), [], [])

    headings = []
    heading_tag_pat = r"<(h[2-4])\b[^>]*>(.*?)</\1>" if is_article else r"<(h[1-4])\b[^>]*>(.*?)</\1>"
    for hm in re.finditer(heading_tag_pat, body_html, re.S | re.I):
        txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", hm.group(2)))
        txt = re.sub(r"\s+", " ", txt).strip()
        if not txt:
            continue
        if is_article:
            if _is_tail_marker(txt, exacts, prefixes, suffixes):
                break
            if txt.lower() in skip_headings or txt == h1:
                continue
        if txt not in headings:
            headings.append(txt)

    # For articles, extract only body blocks (p, li, figcaption, blockquote) without duplicating headings
    blocks = []
    block_tag_pat = (
        r"<(?:p|li|figcaption|blockquote)\b[^>]*>(.*?)</(?:p|li|figcaption|blockquote)>"
        if is_article
        else r"<(?:p|li|figcaption|blockquote|h[1-4])\b[^>]*>(.*?)</(?:p|li|figcaption|blockquote|h[1-4])>"
    )
    for bm in re.finditer(block_tag_pat, body_html, re.S | re.I):
        txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", bm.group(1)))
        txt = re.sub(r"\s+", " ", txt).strip()
        if len(txt) < 2 or re.fullmatch(r"[\W_]+", txt):
            continue
        if is_article and _is_tail_marker(txt, exacts, prefixes, suffixes):
            break
        if txt not in blocks:
            blocks.append(txt)

    return {
        "route": route,
        "url": url,
        "status": "ok",
        "title": title,
        "description": desc,
        "h1": h1,
        "headings": headings,
        "blocks": blocks,
    }


def main():
    os.makedirs(BY_LOCALE_DIR, exist_ok=True)
    os.makedirs(BY_SLUG_DIR, exist_ok=True)
    os.makedirs(FUNCTIONAL_BY_SLUG_DIR, exist_ok=True)

    with open(ROUTES_PATH, "r", encoding="utf-8") as f:
        routes_data = json.load(f)

    article_routes = sorted(
        [r for r in routes_data["all_routes"] if r.startswith("/van-hoa/") or r.startswith("/ke-chuyen/bai-viet/")]
    )
    functional_routes = sorted(
        [r for r in routes_data["all_routes"] if not r.startswith("/van-hoa/") and not r.startswith("/ke-chuyen/bai-viet/")]
    )
    print(f"Extracting {len(article_routes)} articles + {len(functional_routes)} functional pages across {len(LOCALES)} locales...")

    by_slug = {rt: {"route": rt, "locales": {}} for rt in article_routes}
    func_by_slug = {rt: {"route": rt, "locales": {}} for rt in functional_routes}

    for loc in LOCALES:
        markers = _load_i18n_markers(loc)
        loc_articles = []
        for rt in article_routes:
            fp = route_to_filepath(loc, rt)
            art = extract_article(fp, loc, rt, is_article=True, markers=markers)
            loc_articles.append(art)
            by_slug[rt]["locales"][loc] = art

        for rt in functional_routes:
            fp = route_to_filepath(loc, rt)
            func_by_slug[rt]["locales"][loc] = extract_article(fp, loc, rt, is_article=False)

        out_loc = os.path.join(BY_LOCALE_DIR, f"{loc}.json")
        with open(out_loc, "w", encoding="utf-8") as f:
            json.dump(loc_articles, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"  [{loc}] saved {out_loc} ({len(loc_articles)} articles)")

    for rt, data in by_slug.items():
        safe_name = rt.lstrip("/").replace("/", "__") + ".json"
        out_slug = os.path.join(BY_SLUG_DIR, safe_name)
        with open(out_slug, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    for rt, data in func_by_slug.items():
        safe_name = ("home" if rt == "/" else rt.lstrip("/").replace("/", "__")) + ".json"
        out_slug = os.path.join(FUNCTIONAL_BY_SLUG_DIR, safe_name)
        with open(out_slug, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    print(f"Saved {len(by_slug)} article files in {BY_SLUG_DIR}")
    print(f"Saved {len(func_by_slug)} functional page files in {FUNCTIONAL_BY_SLUG_DIR}")


if __name__ == "__main__":
    main()
