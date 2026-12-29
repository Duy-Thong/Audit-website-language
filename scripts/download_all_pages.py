#!/usr/bin/env python3
"""Download all discovered routes across all 8 locales as separate HTML files."""

import json
import os
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_URL = "https://v3-deepculture.vercel.app"
LOCALES = ["vi", "en", "ja", "ko", "zh", "fr", "de", "es"]
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
ROUTES_PATH = os.path.join(ROOT_DIR, "data", "routes.json")
PAGES_DIR = os.path.join(ROOT_DIR, "data", "pages")
MANIFEST_PATH = os.path.join(ROOT_DIR, "data", "download_manifest.json")

import urllib3

_http = urllib3.PoolManager(
    num_pools=4,
    maxsize=32,
    headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml",
    },
)


def route_to_filepath(locale: str, route: str) -> str:
    if route == "/":
        return os.path.join(PAGES_DIR, locale, "index.html")
    rel = route.lstrip("/")
    return os.path.join(PAGES_DIR, locale, f"{rel}.html")


def fetch_one(locale: str, route: str) -> tuple[str, str, int, int]:
    out_path = route_to_filepath(locale, route)
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return locale, route, 200, os.path.getsize(out_path)

    url = f"{BASE_URL}/{locale}{'' if route == '/' else route}"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    for attempt in range(4):
        try:
            resp = _http.request("GET", url, timeout=25.0, retries=urllib3.Retry(total=2, redirect=5))
            status = resp.status
            body = resp.data
            if status == 200:
                with open(out_path, "wb") as f:
                    f.write(body)
                return locale, route, 200, len(body)
            if status in (429, 500, 502, 503, 504):
                time.sleep(1.5 * (attempt + 1))
                continue
            if body:
                with open(out_path, "wb") as f:
                    f.write(body)
            return locale, route, status, len(body)
        except Exception:
            time.sleep(1.5 * (attempt + 1))
    return locale, route, 0, 0


def main():
    with open(ROUTES_PATH, "r", encoding="utf-8") as f:
        routes_data = json.load(f)

    all_routes = routes_data["all_routes"]
    tasks = [(loc, route) for loc in LOCALES for route in all_routes]
    total = len(tasks)
    print(f"Starting download of {total} pages ({len(all_routes)} routes x {len(LOCALES)} locales), urllib3 pooling")

    status_counts = {}
    errors = []
    done = 0
    t0 = time.time()

    with ThreadPoolExecutor(max_workers=20) as ex:
        futs = [ex.submit(fetch_one, loc, rt) for loc, rt in tasks]
        for fut in as_completed(futs):
            loc, rt, st, sz = fut.result()
            status_counts[str(st)] = status_counts.get(str(st), 0) + 1
            if st != 200:
                errors.append({"locale": loc, "route": rt, "status": st})
            done += 1
            if done % 500 == 0 or done == total:
                elapsed = time.time() - t0
                print(f"Progress: {done}/{total} ({elapsed:.1f}s) | statuses={status_counts}", flush=True)

    manifest = {
        "total_tasks": total,
        "status_counts": status_counts,
        "errors_count": len(errors),
        "errors": errors[:200],
    }
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Finished! Manifest saved to {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
