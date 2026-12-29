#!/usr/bin/env python3
"""Audit all 8 locales (i18n JSONs, JS chunks, and downloaded HTML pages) and generate per-language Markdown reports."""

import html as html_lib
import json
import os
import re
from collections import defaultdict

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
I18N_DIR = os.path.join(ROOT_DIR, "data", "i18n")
PAGES_DIR = os.path.join(ROOT_DIR, "data", "pages")
ROUTES_PATH = os.path.join(ROOT_DIR, "data", "routes.json")
HARDCODED_PATH = os.path.join(ROOT_DIR, "data", "hardcoded_js_strings.json")
REPORTS_DIR = os.path.join(ROOT_DIR, "reports")

LOCALES = ["vi", "en", "ja", "ko", "zh", "fr", "de", "es"]
LOCALE_NAMES = {
    "vi": "Tiếng Việt (vi)",
    "en": "English (en)",
    "ja": "日本語 (ja)",
    "ko": "한국어 (ko)",
    "zh": "中文 (zh)",
    "fr": "Français (fr)",
    "de": "Deutsch (de)",
    "es": "Español (es)",
}

VN_DIACRITIC_RE = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđĐ]")
# Exclude French/German/Spanish overlapping accents when checking non-vi European languages
STRICT_VN_ONLY_RE = re.compile(r"[ăằắặẳẵâầấậẩẫêềếệểễôồốộổỗơờớợởỡưừứựửữđĐảạãẻẹẽỉịĩỏọõủụũỷỵỹ]")
PLACEHOLDER_RE = re.compile(r"\{\{[a-zA-Z0-9_]+\}\}|\{[a-zA-Z0-9_]+\}|%[sd]")
HTML_TAG_RE = re.compile(r"</?[a-zA-Z][a-zA-Z0-9]*\b[^>]*>")

IGNORE_IDENTICAL = {
    "DEEP CULTURE", "Deep Culture", "AI", "3D", "GPS", "Email", "OK", "Menu", "Chat",
    "Video", "Audio", "Quiz", "VR", "AR", "URL", "API", "FAQ", "PDF", "QR", "VIP",
    "Vietnam", "Việt Nam", "DeepCulture", "Facebook", "YouTube", "TikTok", "Zalo",
    "Google", "Instagram", "100%", "24/7",
}


def flatten_dict(d, prefix="") -> dict[str, str]:
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            out.update(flatten_dict(v, key))
    elif isinstance(d, list):
        for idx, v in enumerate(d):
            key = f"{prefix}[{idx}]"
            out.update(flatten_dict(v, key))
    else:
        out[prefix] = "" if d is None else str(d)
    return out


def extract_html_signals(fpath: str) -> dict:
    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()

    lang_m = re.search(r'<html[^>]*\blang=["\']([^"\']+)["\']', raw, re.I)
    html_lang = lang_m.group(1) if lang_m else ""

    title_m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
    title = html_lib.unescape(title_m.group(1).strip()) if title_m else ""

    desc_m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)["\']', raw, re.I)
    if not desc_m:
        desc_m = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']description["\']', raw, re.I)
    desc = html_lib.unescape(desc_m.group(1).strip()) if desc_m else ""

    is_not_found = ("NEXT_HTTP_ERROR_FALLBACK;404" in raw) or ("404" in title and "not found" in title.lower())

    # Extract visible text outside <script> and <style>
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", " ", raw, flags=re.S | re.I)
    cleaned = re.sub(r"<style\b[^>]*>.*?</style>", " ", cleaned, flags=re.S | re.I)
    cleaned = re.sub(r"<[^>]+>", "\n", cleaned)
    lines = [html_lib.unescape(ln.strip()) for ln in cleaned.splitlines()]
    visible_lines = [ln for ln in lines if len(ln) >= 3]

    return {
        "size": len(raw),
        "html_lang": html_lang,
        "title": title,
        "description": desc,
        "is_not_found": is_not_found,
        "visible_lines": visible_lines,
    }


def has_vn_leak(text: str, locale: str) -> bool:
    if not text:
        return False
    # Ignore language switcher names like "Tiếng Việt"
    if text.strip() in {"Tiếng Việt", "Việt Nam"}:
        return False
    if locale in ("en", "ja", "ko", "zh"):
        return bool(VN_DIACRITIC_RE.search(text))
    # For fr/de/es, use strict Vietnamese-specific diacritics to avoid false positives on accented Latin
    return bool(STRICT_VN_ONLY_RE.search(text))


def route_to_filepath(locale: str, route: str) -> str:
    if route == "/":
        return os.path.join(PAGES_DIR, locale, "index.html")
    return os.path.join(PAGES_DIR, locale, f"{route.lstrip('/')}.html")


def main():
    os.makedirs(REPORTS_DIR, exist_ok=True)

    # Load all i18n JSONs
    i18n_flat = {}
    for loc in LOCALES:
        with open(os.path.join(I18N_DIR, f"{loc}.json"), "r", encoding="utf-8") as f:
            i18n_flat[loc] = flatten_dict(json.load(f))

    vi_flat = i18n_flat["vi"]
    en_flat = i18n_flat["en"]

    # Load routes & hardcoded JS strings
    with open(ROUTES_PATH, "r", encoding="utf-8") as f:
        routes_data = json.load(f)
    functional_routes = routes_data["functional_routes"]
    van_hoa_routes = routes_data["van_hoa_routes"]

    with open(HARDCODED_PATH, "r", encoding="utf-8") as f:
        hardcoded_js = json.load(f)
    app_hardcoded = [c for c in hardcoded_js if c["is_app_chunk"]]

    summary_rows = []

    for loc in LOCALES:
        cur = i18n_flat[loc]
        critical = []
        major = []
        minor = []

        # 1. i18n key-level checks
        missing_keys = sorted(set(vi_flat.keys()) - set(cur.keys()))
        orphan_keys = sorted(set(cur.keys()) - set(vi_flat.keys()))
        for k in missing_keys:
            major.append(("i18n:missing-key", k, f"Thiếu key so với `vi.json` (giá trị gốc: `{vi_flat[k][:80]}`)"))
        for k in orphan_keys:
            minor.append(("i18n:orphan-key", k, f"Key dư không có trong `vi.json`: `{cur[k][:80]}`"))

        untranslated_vi = []
        untranslated_en = []
        vn_diacritic_leaks = []

        for k, val in sorted(cur.items()):
            vi_val = vi_flat.get(k, "")
            en_val = en_flat.get(k, "")

            if not val.strip():
                critical.append(("i18n:empty-value", k, "Giá trị rỗng hoặc chỉ có khoảng trắng"))
                continue

            # Placeholders check
            vi_ph = sorted(PLACEHOLDER_RE.findall(vi_val))
            cur_ph = sorted(PLACEHOLDER_RE.findall(val))
            if vi_val and vi_ph != cur_ph:
                critical.append(("i18n:placeholder-mismatch", k, f"Lệch placeholder: `vi` có `{vi_ph}`, `{loc}` có `{cur_ph}`"))

            # HTML tag check
            vi_tags = sorted(HTML_TAG_RE.findall(vi_val))
            cur_tags = sorted(HTML_TAG_RE.findall(val))
            if vi_val and vi_tags != cur_tags:
                major.append(("i18n:html-tag-mismatch", k, f"Lệch thẻ HTML: `vi` có `{vi_tags}`, `{loc}` có `{cur_tags}`"))

            # Whitespace / formatting
            if val != val.strip() or "  " in val:
                minor.append(("i18n:whitespace", k, f"Thừa khoảng trắng đầu/cuối hoặc double-space: `{val[:80]}`"))

            if loc != "vi":
                # Identical to Vietnamese (and not an ignored brand/URL/number)
                if (
                    val.strip() == vi_val.strip()
                    and len(val.strip()) > 2
                    and val.strip() not in IGNORE_IDENTICAL
                    and not val.strip().startswith("http")
                    and not val.strip().isdigit()
                ):
                    untranslated_vi.append((k, val))
                    major.append(("i18n:untranslated-vi", k, f"Chưa dịch (giống hệt `vi`): `{val[:100]}`"))
                elif has_vn_leak(val, loc):
                    vn_diacritic_leaks.append((k, val))
                    major.append(("i18n:vn-leak", k, f"Còn sót ký tự/từ tiếng Việt: `{val[:100]}`"))

                if loc not in ("vi", "en") and en_val and val.strip() == en_val.strip():
                    if (
                        len(val.strip()) > 3
                        and val.strip() not in IGNORE_IDENTICAL
                        and not val.strip().startswith("http")
                        and not val.strip().isdigit()
                    ):
                        untranslated_en.append((k, val))
                        minor.append(("i18n:fallback-en", k, f"Giữ nguyên tiếng Anh (`en`): `{val[:100]}`"))
            else:
                # Specific checks for Vietnamese source
                # Check mixed inconsistent brand casing or common typos/punctuation
                if val.endswith("..") and not val.endswith("..."):
                    minor.append(("i18n:punctuation", k, f"Dấu chấm kép `..`: `{val[:80]}`"))

        # 2. Functional pages SSR check (all 16 functional routes)
        func_page_issues = []
        func_ok = 0
        for rt in functional_routes:
            fp = route_to_filepath(loc, rt)
            if not os.path.exists(fp):
                critical.append(("page:missing-file", rt, "Chưa tải được file HTML"))
                continue
            sig = extract_html_signals(fp)
            if sig["is_not_found"]:
                critical.append(("page:404", rt, f"Trang trả về 404 / Not Found (title: `{sig['title']}`)"))
                continue
            func_ok += 1

            # Check <html lang>
            if sig["html_lang"] and not sig["html_lang"].lower().startswith(loc):
                critical.append(("page:wrong-html-lang", rt, f"`<html lang=\"{sig['html_lang']}\">` không khớp `{loc}`"))

            if loc != "vi":
                if has_vn_leak(sig["title"], loc):
                    major.append(("page:title-vn", rt, f"`<title>` vẫn là tiếng Việt: `{sig['title']}`"))
                if has_vn_leak(sig["description"], loc):
                    major.append(("page:meta-desc-vn", rt, f"Meta description vẫn là tiếng Việt: `{sig['description'][:120]}`"))

                # Visible text VN leaks on functional page
                leaked_lines = []
                for ln in sig["visible_lines"]:
                    if has_vn_leak(ln, loc):
                        leaked_lines.append(ln)
                # Deduplicate while preserving order
                leaked_lines = list(dict.fromkeys(leaked_lines))
                if leaked_lines:
                    func_page_issues.append((rt, leaked_lines))
                    major.append((
                        "page:visible-vn-leak",
                        rt,
                        f"Phát hiện {len(leaked_lines)} đoạn text tiếng Việt trên trang `{loc}` (vd: `{leaked_lines[0][:90]}`)",
                    ))

        # 3. /van-hoa/* pages summary (659 pages)
        vh_exists = 0
        vh_404 = 0
        vh_wrong_lang = 0
        vh_title_vn = 0
        vh_body_vn = 0
        vh_sample_leaks = []

        for rt in van_hoa_routes:
            fp = route_to_filepath(loc, rt)
            if not os.path.exists(fp):
                continue
            vh_exists += 1
            sig = extract_html_signals(fp)
            if sig["is_not_found"]:
                vh_404 += 1
            if sig["html_lang"] and not sig["html_lang"].lower().startswith(loc):
                vh_wrong_lang += 1
            if loc != "vi":
                if has_vn_leak(sig["title"], loc):
                    vh_title_vn += 1
                body_leaks = [ln for ln in sig["visible_lines"] if has_vn_leak(ln, loc)]
                if body_leaks:
                    vh_body_vn += 1
                    if len(vh_sample_leaks) < 10:
                        vh_sample_leaks.append((rt, body_leaks[0][:100]))

        # Write per-language Markdown report
        report_path = os.path.join(REPORTS_DIR, f"{loc}.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# Báo cáo Kiểm thử Ngôn ngữ: {LOCALE_NAMES[loc]}\n\n")
            f.write("## 1. Tổng quan\n\n")
            f.write(f"- **Tổng số key i18n (`messages`)**: {len(cur)} / {len(vi_flat)} (chuẩn `vi`)\n")
            f.write(f"- **Số trang chức năng đã kiểm tra**: {func_ok}/{len(functional_routes)} trang HTTP 200\n")
            f.write(f"- **Số trang `/van-hoa/*` đã tải & quét**: {vh_exists}/{len(van_hoa_routes)} trang (404: {vh_404})\n")
            f.write(f"- **Tổng lỗi phát hiện**: Critical: **{len(critical)}** | Major: **{len(major)}** | Minor: **{len(minor)}**\n\n")

            if loc != "vi":
                f.write("### Thống kê độ phủ dịch thuật\n")
                f.write(f"- Key chưa dịch (giống hệt `vi`): **{len(untranslated_vi)}**\n")
                f.write(f"- Key còn ký tự/từ tiếng Việt: **{len(vn_diacritic_leaks)}**\n")
                if loc != "en":
                    f.write(f"- Key giữ nguyên tiếng Anh (`en`): **{len(untranslated_en)}**\n")
                f.write(f"- Trang `/van-hoa/*` có `<title>` tiếng Việt: **{vh_title_vn}/{vh_exists}**\n")
                f.write(f"- Trang `/van-hoa/*` có nội dung tiếng Việt trên HTML: **{vh_body_vn}/{vh_exists}**\n\n")

            def write_issue_section(title: str, items: list):
                f.write(f"## {title} ({len(items)})\n\n")
                if not items:
                    f.write("_Không phát hiện lỗi nào ở mức này._\n\n")
                    return
                f.write("| Loại | Key / Route | Chi tiết |\n")
                f.write("|---|---|---|\n")
                for kind, target, detail in items[:200]:
                    safe_detail = detail.replace("|", "\\|").replace("\n", " ")
                    f.write(f"| `{kind}` | `{target}` | {safe_detail} |\n")
                if len(items) > 200:
                    f.write(f"\n_...và {len(items) - 200} mục khác._\n")
                f.write("\n")

            write_issue_section("2. Lỗi Critical", critical)
            write_issue_section("3. Lỗi Major", major)
            write_issue_section("4. Lỗi Minor", minor)

            if loc != "vi" and func_page_issues:
                f.write("## 5. Chi tiết Text Tiếng Việt lọt trên các Trang Chức năng\n\n")
                for rt, lines in func_page_issues:
                    f.write(f"### Route `{rt}` ({len(lines)} đoạn)\n")
                    for ln in lines[:25]:
                        f.write(f"- `{ln[:140]}`\n")
                    if len(lines) > 25:
                        f.write(f"- _...và {len(lines) - 25} đoạn khác_\n")
                    f.write("\n")

            if loc != "vi" and vh_sample_leaks:
                f.write("## 6. Mẫu các trang `/van-hoa/*` bị lẫn tiếng Việt\n\n")
                for rt, sample in vh_sample_leaks:
                    f.write(f"- `{rt}`: `{sample}`\n")
                f.write("\n")

            if loc != "vi":
                f.write("## 7. Ảnh hưởng từ Chuỗi Hardcode trong JS Chunks\n\n")
                f.write("Các app JS chunks hiện chứa **254 chuỗi tiếng Việt hardcode** nằm ngoài `messages` JSON, khiến giao diện client-side vẫn hiển thị tiếng Việt dù người dùng chọn ngôn ngữ này. Xem danh sách đầy đủ trong [summary.md](./summary.md) và `data/hardcoded_js_strings.json`.\n\n")

        summary_rows.append({
            "locale": loc,
            "keys": len(cur),
            "critical": len(critical),
            "major": len(major),
            "minor": len(minor),
            "untranslated_vi": len(untranslated_vi),
            "untranslated_en": len(untranslated_en),
            "vh_downloaded": vh_exists,
            "vh_body_vn": vh_body_vn,
        })
        print(f"[{loc}] report written: {report_path} (C={len(critical)}, M={len(major)}, m={len(minor)}, vh={vh_exists})")

    # Write summary.md
    summary_path = os.path.join(REPORTS_DIR, "summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("# Tổng hợp Kiểm thử Ngôn ngữ (i18n) — `v3-deepculture.vercel.app`\n\n")
        f.write("## 1. Bảng Tổng kết 8 Ngôn ngữ\n\n")
        f.write("| Locale | Keys | Critical | Major | Minor | Giống `vi` | Giống `en` | `/van-hoa/*` đã tải | `/van-hoa/*` lẫn tiếng Việt |\n")
        f.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")
        for r in summary_rows:
            loc = r["locale"]
            f.write(
                f"| [{loc}](./{loc}.md) | {r['keys']} | {r['critical']} | {r['major']} | {r['minor']} | "
                f"{r['untranslated_vi']} | {r['untranslated_en']} | {r['vh_downloaded']} | {r['vh_body_vn']} |\n"
            )
        f.write("\n## 2. Chuỗi Tiếng Việt Hardcode trong App JS Chunks\n\n")
        f.write("Các chuỗi sau nằm trực tiếp trong JS bundle (không qua `messages` JSON), ảnh hưởng đến tất cả 7 ngôn ngữ ngoài `vi`:\n\n")
        for chunk in app_hardcoded:
            f.write(f"### `{chunk['chunk']}` ({chunk['vietnamese_hardcoded_count']} chuỗi)\n")
            for s in chunk["vietnamese_hardcoded"][:30]:
                f.write(f"- `{s[:140]}`\n")
            if chunk["vietnamese_hardcoded_count"] > 30:
                f.write(f"- _...và {chunk['vietnamese_hardcoded_count'] - 30} chuỗi khác (xem `data/hardcoded_js_strings.json`)_\n")
            f.write("\n")

    print(f"Summary written: {summary_path}")


if __name__ == "__main__":
    main()
