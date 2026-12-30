#!/usr/bin/env python3
"""One-command pipeline: crawl -> extract -> sync_status -> make_batches --only-new."""

import argparse
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def run_step(script_rel: str, extra_args: list[str] | None = None) -> None:
    cmd = [sys.executable, "-u", str(REPO_ROOT / script_rel), *(extra_args or [])]
    print(f"\n>>> Running: {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=REPO_ROOT)
    if res.returncode != 0:
        sys.exit(res.returncode)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run full crawl + extract + batch preparation in one command.")
    parser.add_argument("--skip-js", action="store_true", help="Skip 04_scan_js_hardcoded.py")
    parser.add_argument("--all-batches", action="store_true", help="Do not pass --only-new to make_batches.py")
    args = parser.parse_args()

    run_step("scripts/crawl/02_discover_routes_and_chunks.py")
    run_step("scripts/crawl/00_detect_locales.py")
    run_step("scripts/crawl/01_extract_i18n.py")
    run_step("scripts/crawl/03_download_all_pages.py")
    if not args.skip_js:
        run_step("scripts/crawl/04_scan_js_hardcoded.py")
    run_step("scripts/crawl/05_extract_articles_and_functional.py")
    run_step("scripts/agy/sync_status.py", ["--save"])
    run_step("scripts/agy/make_batches.py", [] if args.all_batches else ["--only-new"])


if __name__ == "__main__":
    main()
