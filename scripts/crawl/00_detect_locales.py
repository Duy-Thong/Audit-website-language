#!/usr/bin/env python3
"""Auto-detect active locales from live site JS chunks and update scripts/config.py if new ones appear."""

import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import BASE_SITE_URL, CHUNKS_DIR, LOCALE_NAMES, REPO_ROOT, SOURCE_LOCALE, TARGET_LOCALES

CONFIG_PATH = REPO_ROOT / "scripts" / "config.py"


def extract_candidate_locales() -> dict[str, str]:
    """Scan local JS chunks (or live homepage chunks) for locale metadata."""
    candidates: dict[str, str] = {}
    pat = re.compile(
        r'code:"([a-z]{2})",[^}]*?viLabel:"([^"]+)",nativeLabel:"([^"]+)"'
    )
    for js_file in sorted(CHUNKS_DIR.glob("*.js")):
        txt = js_file.read_text(encoding="utf-8", errors="ignore")
        if "viLabel" not in txt:
            continue
        for m in pat.finditer(txt):
            code, vi_lbl, nat_lbl = m.group(1), m.group(2), m.group(3)
            # Decode \xNN or \uNNNN escapes if present
            try:
                vi_lbl = json.loads(f'"{vi_lbl}"')
                nat_lbl = json.loads(f'"{nat_lbl}"')
            except Exception:
                pass
            candidates[code] = nat_lbl if nat_lbl == vi_lbl else f"{vi_lbl} ({nat_lbl})"
    return candidates


def is_locale_live(code: str) -> bool:
    url = f"{BASE_SITE_URL}/{code}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status == 200 and f"/{code}" in resp.geturl()
    except Exception:
        return False


def update_config(new_locales: list[str], candidates: dict[str, str]) -> None:
    updated_targets = [*TARGET_LOCALES, *new_locales]
    updated_names = dict(LOCALE_NAMES)
    for code in new_locales:
        updated_names[code] = candidates.get(code, code)

    text = CONFIG_PATH.read_text(encoding="utf-8")

    # Replace TARGET_LOCALES block
    t_lines = ["TARGET_LOCALES = ["]
    for i in range(0, len(updated_targets), 7):
        chunk = ", ".join(f'"{c}"' for c in updated_targets[i : i + 7])
        t_lines.append(f"    {chunk},")
    t_lines.append("]")
    new_t_block = "\n".join(t_lines)
    text = re.sub(r"TARGET_LOCALES = \[.*?\]", new_t_block, text, flags=re.S)

    # Replace LOCALE_NAMES block
    n_lines = ["LOCALE_NAMES = {"]
    for k, v in updated_names.items():
        n_lines.append(f'    "{k}": "{v}",')
    n_lines.append("}")
    new_n_block = "\n".join(n_lines)
    text = re.sub(r"LOCALE_NAMES = \{.*?\}", new_n_block, text, flags=re.S)

    CONFIG_PATH.write_text(text, encoding="utf-8")


def main() -> None:
    candidates = extract_candidate_locales()
    known = {SOURCE_LOCALE, *TARGET_LOCALES}
    unknown = [c for c in candidates if c not in known]

    if not unknown:
        print(f"All {len(known)} locales in config.py are up to date (no new locales in chunks).")
        return

    print(f"Found {len(unknown)} candidate locale(s) not in config.py: {unknown}. Probing live site...")
    live_new = [c for c in unknown if is_locale_live(c)]
    if not live_new:
        print("None of the candidate locales are live (HTTP 200) yet. config.py unchanged.")
        return

    update_config(live_new, candidates)
    print(f"Auto-added {len(live_new)} active locale(s) to scripts/config.py: {live_new}")


if __name__ == "__main__":
    main()
