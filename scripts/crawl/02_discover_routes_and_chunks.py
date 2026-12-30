#!/usr/bin/env python3
"""Discover all routes (sitemap + crawled internal links + JS chunks) and download static JS chunks."""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ALL_LOCALES, BASE_SITE_URL as BASE_URL, CHUNKS_DIR as _CHUNKS_DIR, REPO_ROOT, ROUTES_PATH as _ROUTES_PATH

ROOT_DIR = str(REPO_ROOT)
CHUNKS_DIR = str(_CHUNKS_DIR)
ROUTES_PATH = str(_ROUTES_PATH)

SEED_ROUTES = [
    "/",
    "/chat",
    "/cong-dong",
    "/dong-chay-thoi-gian",
    "/hoc-tieng-viet",
    "/ke-chuyen",
    "/kham-pha",
    "/ban-do",
    "/gioi-thieu",
    "/lien-he",
]

LOCALES = set(ALL_LOCALES)


def fetch_text(url: str) -> tuple[int, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return 0, ""


def normalize_route(path: str) -> str | None:
    if not path.startswith("/"):
        return None
    if path.startswith("/_next/") or path.startswith("/api/") or path.startswith("/icons/"):
        return None
    if any(path.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico", ".css", ".js", ".woff2", ".xml", ".txt", ".json")):
        return None
    path = path.split("#")[0].split("?")[0].rstrip("/") or "/"
    # Strip leading locale prefix if present
    parts = path.split("/")
    if len(parts) > 1 and parts[1] in LOCALES:
        rest = "/" + "/".join(parts[2:])
        path = rest.rstrip("/") or "/"
    return path


def main():
    os.makedirs(CHUNKS_DIR, exist_ok=True)

    # 1. Sitemap routes
    _, sm_xml = fetch_text(f"{BASE_URL}/sitemap.xml")
    sitemap_routes = set()
    for loc in re.findall(r"<loc>(.*?)</loc>", sm_xml):
        parsed = urllib.parse.urlparse(loc)
        nr = normalize_route(parsed.path)
        if nr:
            sitemap_routes.add(nr)
    print(f"Sitemap routes: {len(sitemap_routes)}")

    # 2. Crawl seed routes in /vi to discover internal links & script chunks
    discovered_functional = set()
    script_urls = set()
    to_visit = list(SEED_ROUTES)
    visited = set()

    while to_visit:
        route = to_visit.pop(0)
        if route in visited:
            continue
        visited.add(route)
        url = f"{BASE_URL}/vi{'' if route == '/' else route}"
        status, html = fetch_text(url)
        if status != 200 or not html:
            continue
        discovered_functional.add(route)

        for sc in re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html):
            if sc.startswith("/_next/static/"):
                script_urls.add(sc)

        for href in re.findall(r'href=["\'](/[^"\'#?]*)["\']', html):
            nr = normalize_route(href)
            if nr and not nr.startswith("/van-hoa/") and nr not in visited and nr not in to_visit:
                # Follow functional pages & /ke-chuyen articles
                to_visit.append(nr)

        # Also extract hrefs inside RSC payload
        for href in re.findall(r'"href":"(/[^"\\?#]*)"', html):
            nr = normalize_route(href)
            if nr and not nr.startswith("/van-hoa/") and nr not in visited and nr not in to_visit:
                to_visit.append(nr)

    print(f"Discovered non-sitemap/functional routes: {len(discovered_functional)}")
    print("Functional routes:", sorted(discovered_functional))
    print(f"Discovered script chunks from HTML: {len(script_urls)}")

    # 3. Download script chunks
    def download_chunk(sc_path: str):
        full_url = f"{BASE_URL}{sc_path}"
        _, content = fetch_text(full_url)
        if content:
            safe_name = urllib.parse.unquote(sc_path).lstrip("/").replace("/", "__")
            out_path = os.path.join(CHUNKS_DIR, safe_name)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(content)
            return safe_name, len(content)
        return sc_path, 0

    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(download_chunk, s) for s in sorted(script_urls)]
        for fut in as_completed(futs):
            name, sz = fut.result()
            if sz:
                print(f"  chunk: {name} ({sz} bytes)")

    all_routes = sorted(sitemap_routes | discovered_functional)
    functional_only = sorted(r for r in all_routes if not r.startswith("/van-hoa/"))
    van_hoa_only = sorted(r for r in all_routes if r.startswith("/van-hoa/"))

    data = {
        "total_unique_routes": len(all_routes),
        "functional_count": len(functional_only),
        "van_hoa_count": len(van_hoa_only),
        "functional_routes": functional_only,
        "van_hoa_routes": van_hoa_only,
        "all_routes": all_routes,
    }
    with open(ROUTES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Saved {ROUTES_PATH}: {len(all_routes)} total routes ({len(functional_only)} functional, {len(van_hoa_only)} /van-hoa/*)")


if __name__ == "__main__":
    main()
