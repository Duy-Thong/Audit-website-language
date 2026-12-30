#!/usr/bin/env python3
"""Extract i18n `messages` JSON dictionaries for all 8 locales from v3-deepculture.vercel.app."""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ALL_LOCALES as LOCALES, BASE_SITE_URL as BASE_URL, I18N_DIR

OUT_DIR = str(I18N_DIR)


def fetch_html(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def extract_rsc_stream(html: str) -> str:
    """Reconstruct the concatenated RSC flight stream from self.__next_f.push(...) scripts."""
    chunks = []
    # Match self.__next_f.push([1,"..."])
    pattern = re.compile(r'self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)', re.DOTALL)
    for m in pattern.finditer(html):
        raw = m.group(1)
        try:
            decoded = json.loads(f'"{raw}"')
            chunks.append(decoded)
        except json.JSONDecodeError:
            chunks.append(raw)
    return "".join(chunks)


def extract_messages_from_rsc(rsc_text: str) -> dict:
    """Find `"messages":{...}` in the RSC stream and parse the balanced JSON object."""
    marker = '"messages":{'
    idx = rsc_text.find(marker)
    if idx == -1:
        raise ValueError("Could not find '\"messages\":{' in RSC stream")
    start = idx + len('"messages":')
    # Balanced brace parser respecting strings and escapes
    depth = 0
    in_str = False
    escape = False
    for i in range(start, len(rsc_text)):
        ch = rsc_text[i]
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    json_str = rsc_text[start : i + 1]
                    return json.loads(json_str)
    raise ValueError("Unbalanced braces while parsing messages JSON")


def count_leaves(obj) -> int:
    if isinstance(obj, dict):
        return sum(count_leaves(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(count_leaves(v) for v in obj)
    return 1


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for loc in LOCALES:
        url = f"{BASE_URL}/{loc}"
        html = fetch_html(url)
        rsc = extract_rsc_stream(html)
        messages = extract_messages_from_rsc(rsc)
        out_path = os.path.join(OUT_DIR, f"{loc}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
            f.write("\n")
        leaves = count_leaves(messages)
        print(f"[{loc}] saved {out_path} ({len(messages)} namespaces, {leaves} leaf keys)")


if __name__ == "__main__":
    main()
