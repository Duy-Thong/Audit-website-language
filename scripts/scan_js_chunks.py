#!/usr/bin/env python3
"""Scan downloaded Next.js JS chunks for hardcoded Vietnamese/English UI strings outside i18n."""

import json
import os
import re

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
CHUNKS_DIR = os.path.join(ROOT_DIR, "data", "chunks")
I18N_VI_PATH = os.path.join(ROOT_DIR, "data", "i18n", "vi.json")
OUT_PATH = os.path.join(ROOT_DIR, "data", "hardcoded_js_strings.json")

VN_RE = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđĐ]")
STR_RE = re.compile(r'"((?:[^"\\]|\\.){2,300})"|\'((?:[^\'\\]|\\.){2,300})\'')


def flatten_values(obj, out=None):
    if out is None:
        out = set()
    if isinstance(obj, dict):
        for v in obj.values():
            flatten_values(v, out)
    elif isinstance(obj, list):
        for v in obj:
            flatten_values(v, out)
    elif isinstance(obj, str):
        out.add(obj.strip())
    return out


def main():
    with open(I18N_VI_PATH, "r", encoding="utf-8") as f:
        vi_messages = json.load(f)
    vi_strings = flatten_values(vi_messages)

    results = []
    for fname in sorted(os.listdir(CHUNKS_DIR)):
        if not fname.endswith(".js"):
            continue
        fpath = os.path.join(CHUNKS_DIR, fname)
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            js = f.read()

        vn_hits = set()
        for m in STR_RE.finditer(js):
            raw = m.group(1) or m.group(2)
            try:
                val = json.loads(f'"{raw}"') if m.group(1) else raw
            except Exception:
                val = raw
            val_s = val.strip()
            if VN_RE.search(val_s):
                # Skip if exact match in vi.json (already i18n or fallback) or language selector label
                if val_s not in vi_strings:
                    vn_hits.add(val_s)

        if vn_hits:
            results.append({
                "chunk": fname,
                "is_app_chunk": "__app__" in fname,
                "vietnamese_hardcoded_count": len(vn_hits),
                "vietnamese_hardcoded": sorted(vn_hits),
            })

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
        f.write("\n")

    app_hits = sum(r["vietnamese_hardcoded_count"] for r in results if r["is_app_chunk"])
    lib_hits = sum(r["vietnamese_hardcoded_count"] for r in results if not r["is_app_chunk"])
    print(f"Saved {OUT_PATH}: {len(results)} chunks with Vietnamese strings ({app_hits} in app chunks, {lib_hits} in vendor/shared chunks)")


if __name__ == "__main__":
    main()
