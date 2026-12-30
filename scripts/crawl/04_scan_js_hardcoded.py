#!/usr/bin/env python3
"""Scan downloaded Next.js JS chunks for hardcoded Vietnamese UI strings outside i18n."""

import json
import os
import re

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
CHUNKS_DIR = os.path.join(ROOT_DIR, "data", "chunks")
I18N_VI_PATH = os.path.join(ROOT_DIR, "data", "i18n", "vi.json")
OUT_PATH = os.path.join(ROOT_DIR, "data", "hardcoded_js_strings.json")
SPARSE_OUT_PATH = os.path.join(ROOT_DIR, "data", "hardcoded", "js_hardcoded.json")

# Dùng tập dấu đặc trưng chỉ có ở tiếng Việt để không bắt nhầm tiếng Pháp / Tây Ban Nha / Séc
VN_RE = re.compile(
    r"[ăĂđĐơƠưƯảãạấầẩẫậắằẳẵặẻẽẹếềểễệỉĩịỏõọốồổỗộớờởỡợủũụứừửữựỷỹỵ"
    r"ẢÃẠẤẦẨẪẬẮẰẲẴẶẺẼẸẾỀỂỄỆỈĨỊỎÕỌỐỒỔỖỘỚỜỞỠỢỦŨỤỨỪỬỮỰỶỸỴ]"
)
HEX_ESC_RE = re.compile(r"\\x([0-9a-fA-F]{2})")
UNI_ESC_RE = re.compile(r"\\u([0-9a-fA-F]{4})")
UNI_BRACE_RE = re.compile(r"\\u\{([0-9a-fA-F]+)\}")
CODE_NOISE_RE = re.compile(
    r"(?:=>|function\s*\(|\breturn\b|\bconst\b|\blet\b|\bvar\b|\.\s*replace\s*\(|\.\s*map\s*\(|\.\s*filter\s*\(|\^\(\?:)"
)


def decode_js_string(raw: str) -> str:
    s = UNI_BRACE_RE.sub(lambda m: chr(int(m.group(1), 16)), raw)
    s = UNI_ESC_RE.sub(lambda m: chr(int(m.group(1), 16)), s)
    s = HEX_ESC_RE.sub(lambda m: chr(int(m.group(1), 16)), s)
    s = (
        s.replace("\\n", " ")
        .replace("\\r", " ")
        .replace("\\t", " ")
        .replace('\\"', '"')
        .replace("\\'", "'")
        .replace("\\\\", "\\")
    )
    return re.sub(r"\s+", " ", s).strip()


def extract_js_string_literals(js: str) -> list[str]:
    """Lexer-based JS string literal extractor (handles quotes & escapes without spanning across code)."""
    out: list[str] = []
    n = len(js)
    i = 0
    while i < n:
        ch = js[i]
        if ch in ('"', "'", "`"):
            quote = ch
            i += 1
            buf: list[str] = []
            while i < n:
                c = js[i]
                if c == "\\":
                    if i + 1 < n:
                        buf.append(js[i : i + 2])
                        i += 2
                        continue
                    i += 1
                    break
                if c == quote:
                    i += 1
                    break
                if c == "\n" and quote != "`":
                    buf = []
                    break
                buf.append(c)
                i += 1
            if buf:
                raw = "".join(buf)
                if 2 <= len(raw) <= 600:
                    out.append(raw)
            continue
        i += 1
    return out


def chunk_to_route_hint(fname: str) -> str:
    if "__app__" not in fname:
        return "(shared/vendor)"
    part = fname.split("__app__", 1)[1]
    part = re.sub(r"-[0-9a-f]+\.js$", "", part)
    part = re.sub(r"^__?\[locale\]", "", part)
    part = re.sub(r"__page$", "", part)
    part = part.replace("__", "/").strip("/")
    return "/" if not part or part == "page" else "/" + part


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
        out.add(re.sub(r"\s+", " ", obj).strip())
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
        for raw in extract_js_string_literals(js):
            val_s = decode_js_string(raw)
            if len(val_s) < 2 or not VN_RE.search(val_s):
                continue
            if CODE_NOISE_RE.search(val_s):
                continue
            if val_s in vi_strings:
                continue
            vn_hits.add(val_s)

        if vn_hits:
            results.append({
                "chunk": fname,
                "route_hint": chunk_to_route_hint(fname),
                "is_app_chunk": "__app__" in fname,
                "vietnamese_hardcoded_count": len(vn_hits),
                "vietnamese_hardcoded": sorted(vn_hits),
            })

    os.makedirs(os.path.dirname(SPARSE_OUT_PATH), exist_ok=True)
    for path in (OUT_PATH, SPARSE_OUT_PATH):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
            f.write("\n")

    app_hits = sum(r["vietnamese_hardcoded_count"] for r in results if r["is_app_chunk"])
    lib_hits = sum(r["vietnamese_hardcoded_count"] for r in results if not r["is_app_chunk"])
    print(f"Saved {OUT_PATH} & {SPARSE_OUT_PATH}: {len(results)} chunks ({app_hits} in app chunks, {lib_hits} in vendor/shared chunks)")


if __name__ == "__main__":
    main()
