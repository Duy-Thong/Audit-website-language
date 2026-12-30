#!/usr/bin/env python3
"""Shared configuration for all crawl and AGY audit scripts."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

BASE_SITE_URL = "https://v3-deepculture.vercel.app"
SOURCE_LOCALE = "vi"
TARGET_LOCALES = [
    "en", "ja", "ko", "zh", "fr", "de", "es",
    "it", "ru", "th", "id", "lo", "ar", "cs", "pl",
]
ALL_LOCALES = [SOURCE_LOCALE, *TARGET_LOCALES]

LOCALE_NAMES = {
    "vi": "Vietnamese (Tiếng Việt)",
    "en": "English",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "zh": "Chinese Simplified (中文)",
    "fr": "French (Français)",
    "de": "German (Deutsch)",
    "es": "Spanish (Español)",
    "it": "Italian (Italiano)",
    "ru": "Russian (Русский)",
    "th": "Thai (ไทย)",
    "id": "Indonesian (Bahasa Indonesia)",
    "lo": "Lao (ລາວ)",
    "ar": "Arabic (العربية)",
    "cs": "Czech (Čeština)",
    "pl": "Polish (Polski)",
}

DATA_DIR = REPO_ROOT / "data"
PAGES_DIR = DATA_DIR / "pages"
I18N_DIR = DATA_DIR / "i18n"
CHUNKS_DIR = DATA_DIR / "chunks"
ROUTES_PATH = DATA_DIR / "routes.json"
MANIFEST_PATH = DATA_DIR / "download_manifest.json"
ARTICLES_BY_SLUG_DIR = DATA_DIR / "articles" / "by-slug"
FUNCTIONAL_BY_SLUG_DIR = DATA_DIR / "functional" / "by-slug"

OUT_DIR = REPO_ROOT / "audit-reports" / "agy_20261229_152226"
BUGS_DIR = OUT_DIR / "all-bugs"
WAVE_FILE = REPO_ROOT / "scripts" / "agy" / "wave_results.json"
BATCHES_FILE = REPO_ROOT / "scripts" / "agy" / "batches.json"
REVIEW_STATE_FILE = REPO_ROOT / "scripts" / "agy" / "review_state.json"
