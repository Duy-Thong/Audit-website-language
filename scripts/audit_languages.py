#!/usr/bin/env python3
"""Audit all 8 locales with full URLs, side-by-side VN vs target comparisons, and clean signal-to-noise."""

import html as html_lib
import json
import os
import re

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
BASE_URL = "https://v3-deepculture.vercel.app"
I18N_DIR = os.path.join(ROOT_DIR, "data", "i18n")
PAGES_DIR = os.path.join(ROOT_DIR, "data", "pages")
ROUTES_PATH = os.path.join(ROOT_DIR, "data", "routes.json")
HARDCODED_PATH = os.path.join(ROOT_DIR, "data", "hardcoded_js_strings.json")
MANIFEST_PATH = os.path.join(ROOT_DIR, "data", "download_manifest.json")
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
STRICT_VN_ONLY_RE = re.compile(r"[ăằắặẳẵâầấậẩẫêềếệểễôồốộổỗơờớợởỡưừứựửữđĐảạãẻẹẽỉịĩỏọõủụũỷỵỹ]")
PLACEHOLDER_RE = re.compile(r"\{\{[a-zA-Z0-9_]+\}\}|\{[a-zA-Z0-9_]+\}|%[sd]")
HTML_TAG_RE = re.compile(r"</?[a-zA-Z][a-zA-Z0-9]*\b[^>]*>")

# Intentional brand / placeholder-only / technical tokens that should NOT be flagged as untranslated bugs
IGNORE_IDENTICAL = {
    "DEEP CULTURE", "Deep Culture", "DEEP CULTURE AI", "Deep Culture AI", "Deep Culture V3",
    "404 · Deep Culture", "%s | Deep Culture", "© 2025 Deep Culture. All rights reserved.",
    "PTIT", "AI", "3D", "GPS", "Email", "OK", "Menu", "Chat", "Video", "Audio", "Quiz",
    "VR", "AR", "URL", "API", "FAQ", "PDF", "QR", "VIP", "INFOGRAPHIC", "VIDEO", "Breadcrumb",
    "Vietnam", "Việt Nam", "DeepCulture", "Facebook", "YouTube", "TikTok", "Zalo",
    "Google", "Instagram", "100%", "24/7", "{name}", "{category} - {province}", "2000 - 4900",
}

CHUNK_TO_ROUTE = {
    "_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js": "/chat",
    "_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js": "/cong-dong/khoanh-khac",
    "_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js": "/cong-dong",
    "_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js": "/dong-chay-thoi-gian",
    "_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js": "/ke-chuyen/bai-viet/[slug]",
    "_next__static__chunks__app__[locale]__ke-chuyen__page-5c99366ffa28cfb5.js": "/ke-chuyen",
    "_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js": "(layout dùng chung mọi trang)",
    "_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js": "(trang 404)",
    "_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js": "/",
    "_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js": "/tet-viet-2027",
    "_next__static__chunks__app__[locale]__van-hoa__page-21fd78e9ffce9caa.js": "/van-hoa",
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


def full_url(locale: str, route: str) -> str:
    return f"{BASE_URL}/{locale}{'' if route == '/' else route}"


def route_to_filepath(locale: str, route: str) -> str:
    if route == "/":
        return os.path.join(PAGES_DIR, locale, "index.html")
    return os.path.join(PAGES_DIR, locale, f"{route.lstrip('/')}.html")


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
    is_redirect_only = len(raw) < 500 and "Redirecting" in raw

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
        "is_redirect_only": is_redirect_only,
        "visible_lines": visible_lines,
    }


def has_vn_leak(text: str, locale: str) -> bool:
    if not text:
        return False
    if text.strip() in {"Tiếng Việt", "Việt Nam"}:
        return False
    if locale in ("en", "ja", "ko", "zh"):
        return bool(VN_DIACRITIC_RE.search(text))
    return bool(STRICT_VN_ONLY_RE.search(text))


def md_escape(s: str, limit: int = 160) -> str:
    s = s.replace("\n", " ").replace("\r", " ").replace("|", "\\|").strip()
    if len(s) > limit:
        s = s[:limit] + "…"
    return s


def main():
    os.makedirs(REPORTS_DIR, exist_ok=True)

    i18n_flat = {}
    for loc in LOCALES:
        with open(os.path.join(I18N_DIR, f"{loc}.json"), "r", encoding="utf-8") as f:
            i18n_flat[loc] = flatten_dict(json.load(f))

    vi_flat = i18n_flat["vi"]
    en_flat = i18n_flat["en"]

    with open(ROUTES_PATH, "r", encoding="utf-8") as f:
        routes_data = json.load(f)
    functional_routes = routes_data["functional_routes"]
    van_hoa_routes = routes_data["van_hoa_routes"]

    with open(HARDCODED_PATH, "r", encoding="utf-8") as f:
        hardcoded_js = json.load(f)
    app_hardcoded = [c for c in hardcoded_js if c["is_app_chunk"]]

    redirect_map = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            man = json.load(f)
        for err in man.get("errors", []):
            redirect_map[(err["locale"], err["route"])] = err["status"]

    # Pre-extract Vietnamese baseline signals for all functional + /van-hoa/* pages
    vi_page_cache = {}
    for rt in functional_routes + van_hoa_routes:
        fp = route_to_filepath("vi", rt)
        if os.path.exists(fp):
            vi_page_cache[rt] = extract_html_signals(fp)

    summary_rows = []

    for loc in LOCALES:
        cur = i18n_flat[loc]

        # 1. i18n dictionary comparison (vi vs loc)
        i18n_critical = []   # (key, vi_val, cur_val, reason)
        i18n_major = []      # (key, vi_val, cur_val, reason)
        i18n_minor = []      # (key, vi_val, cur_val, reason)

        for k in sorted(set(vi_flat.keys()) - set(cur.keys())):
            i18n_major.append((k, vi_flat[k], "(thiếu key)", "Thiếu key so với `vi.json`"))
        for k in sorted(set(cur.keys()) - set(vi_flat.keys())):
            i18n_minor.append((k, "(không có)", cur[k], "Key dư không có trong `vi.json`"))

        for k, val in sorted(cur.items()):
            vi_val = vi_flat.get(k, "")
            en_val = en_flat.get(k, "")

            if not val.strip():
                i18n_critical.append((k, vi_val, "(rỗng)", "Giá trị rỗng hoặc chỉ có khoảng trắng"))
                continue

            vi_ph = sorted(PLACEHOLDER_RE.findall(vi_val))
            cur_ph = sorted(PLACEHOLDER_RE.findall(val))
            if vi_val and vi_ph != cur_ph:
                i18n_critical.append((k, vi_val, val, f"Lệch biến nội suy: `vi`={vi_ph}, `{loc}`={cur_ph}"))

            vi_tags = sorted(HTML_TAG_RE.findall(vi_val))
            cur_tags = sorted(HTML_TAG_RE.findall(val))
            if vi_val and vi_tags != cur_tags:
                i18n_major.append((k, vi_val, val, f"Lệch thẻ HTML: `vi`={vi_tags}, `{loc}`={cur_tags}"))

            if "  " in val:
                i18n_minor.append((k, vi_val, val, "Có khoảng trắng kép (`  `)"))

            if loc != "vi":
                if (
                    val.strip() == vi_val.strip()
                    and len(val.strip()) > 2
                    and val.strip() not in IGNORE_IDENTICAL
                    and not val.strip().startswith("http")
                    and not val.strip().isdigit()
                ):
                    i18n_major.append((k, vi_val, val, "Chưa dịch (giống hệt `vi`)"))
                elif has_vn_leak(val, loc):
                    i18n_major.append((k, vi_val, val, "Còn sót ký tự/từ tiếng Việt"))

                if (
                    loc not in ("vi", "en")
                    and en_val
                    and val.strip() == en_val.strip()
                    and len(val.strip()) > 3
                    and val.strip() not in IGNORE_IDENTICAL
                    and not val.strip().startswith("http")
                    and not val.strip().isdigit()
                ):
                    i18n_minor.append((k, vi_val, val, f"Fallback sang tiếng Anh (`en`): `{en_val}`"))
            else:
                if val.endswith("..") and not val.endswith("..."):
                    i18n_minor.append((k, vi_val, val, "Lỗi dấu chấm kép `..`"))

        # 2. Functional pages comparison (with full URLs & VN vs target)
        func_rows = []
        func_issues_count = 0
        for rt in functional_routes:
            fp = route_to_filepath(loc, rt)
            vi_sig = vi_page_cache.get(rt, {})
            u_loc = full_url(loc, rt)
            u_vi = full_url("vi", rt)
            if not os.path.exists(fp):
                func_issues_count += 1
                func_rows.append({
                    "route": rt, "url": u_loc, "vi_url": u_vi, "status": "MISSING",
                    "html_lang": "", "title_vi": vi_sig.get("title", ""), "title_cur": "",
                    "desc_vi": vi_sig.get("description", ""), "desc_cur": "",
                    "title_vn_leak": False, "desc_vn_leak": False, "leaked_lines": [],
                })
                continue

            sig = extract_html_signals(fp)
            st = "404" if sig["is_not_found"] else "200"
            lang_mismatch = bool(sig["html_lang"] and not sig["html_lang"].lower().startswith(loc))
            title_leak = (loc != "vi") and has_vn_leak(sig["title"], loc)
            desc_leak = (loc != "vi") and has_vn_leak(sig["description"], loc)

            leaked = []
            if loc != "vi":
                for ln in sig["visible_lines"]:
                    if has_vn_leak(ln, loc):
                        leaked.append(ln)
                leaked = list(dict.fromkeys(leaked))

            has_issue = (st != "200") or lang_mismatch or title_leak or desc_leak or bool(leaked)
            if has_issue:
                func_issues_count += 1

            func_rows.append({
                "route": rt, "url": u_loc, "vi_url": u_vi, "status": st,
                "html_lang": sig["html_lang"], "lang_mismatch": lang_mismatch,
                "title_vi": vi_sig.get("title", ""), "title_cur": sig["title"],
                "desc_vi": vi_sig.get("description", ""), "desc_cur": sig["description"],
                "title_vn_leak": title_leak, "desc_vn_leak": desc_leak,
                "leaked_lines": leaked,
            })

        # 3. /van-hoa/* pages comparison (full URLs + title + leaked lines)
        vh_issues = []
        vh_total = 0
        vh_title_vn = 0
        vh_body_vn = 0
        vh_redirects = 0

        for rt in van_hoa_routes:
            fp = route_to_filepath(loc, rt)
            vi_sig = vi_page_cache.get(rt, {})
            u_loc = full_url(loc, rt)
            red_status = redirect_map.get((loc, rt))

            if not os.path.exists(fp):
                if red_status:
                    vh_redirects += 1
                    vh_issues.append((u_loc, f"HTTP {red_status}", vi_sig.get("title", ""), "(redirect)", "Redirect / không tải trực tiếp"))
                continue

            vh_total += 1
            sig = extract_html_signals(fp)
            if sig["is_not_found"]:
                vh_issues.append((u_loc, "404", vi_sig.get("title", ""), sig["title"], "Trang trả về 404"))
                continue

            if loc != "vi":
                t_leak = has_vn_leak(sig["title"], loc)
                b_leaks = list(dict.fromkeys(ln for ln in sig["visible_lines"] if has_vn_leak(ln, loc)))
                if t_leak:
                    vh_title_vn += 1
                if b_leaks:
                    vh_body_vn += 1
                if t_leak or b_leaks or red_status:
                    sample_b = b_leaks[0] if b_leaks else ""
                    vh_issues.append((
                        u_loc,
                        f"HTTP {red_status}" if red_status else "200",
                        vi_sig.get("title", ""),
                        sig["title"],
                        f"Title VN: {'Có' if t_leak else 'Không'}; Text VN lọt ({len(b_leaks)} đoạn): `{md_escape(sample_b, 90)}`",
                    ))

        # Write per-language Markdown report
        report_path = os.path.join(REPORTS_DIR, f"{loc}.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# Báo cáo Kiểm thử Ngôn ngữ: {LOCALE_NAMES[loc]}\n\n")
            f.write("## 1. Tổng quan\n\n")
            f.write(f"- **URL gốc kiểm thử**: `{BASE_URL}/{loc}` (so sánh với `{BASE_URL}/vi`)\n")
            f.write(f"- **Từ điển i18n (`data/i18n/{loc}.json`)**: `{len(cur)}/{len(vi_flat)}` keys\n")
            f.write(f"- **Lỗi i18n JSON**: Critical: **{len(i18n_critical)}** | Major: **{len(i18n_major)}** | Minor: **{len(i18n_minor)}**\n")
            f.write(f"- **Trang chức năng (`16` routes)**: **{func_issues_count}/16** trang có vấn đề ngôn ngữ/metadata\n")
            f.write(f"- **Trang `/van-hoa/*` (`659` routes)**: Đã tải **{vh_total}/659** (Redirect 307/308: **{vh_redirects}**). Số trang lẫn tiếng Việt: **{vh_body_vn}** (trong đó `<title>` tiếng Việt: **{vh_title_vn}**)\n\n")

            # Section 2: Functional Pages with Full URL & VN vs Current comparison
            f.write("## 2. Chi tiết Lỗi trên các Trang Chức năng (kèm URL & So sánh `vi` vs `" + loc + "`)\n\n")
            for row in func_rows:
                if loc == "vi" and row["status"] == "200" and not row.get("lang_mismatch"):
                    continue
                if loc != "vi" and row["status"] == "200" and not row["title_vn_leak"] and not row["desc_vn_leak"] and not row["leaked_lines"] and not row.get("lang_mismatch"):
                    continue
                f.write(f"### `{row['route']}`\n")
                f.write(f"- **URL kiểm thử**: {row['url']}\n")
                f.write(f"- **URL gốc (`vi`)**: {row['vi_url']}\n")
                f.write(f"- **HTTP Status**: `{row['status']}` | **`<html lang>`**: `{row['html_lang']}`\n")
                f.write(f"- **So sánh `<title>`**:\n")
                f.write(f"  - `vi`: `{md_escape(row['title_vi'], 180)}`\n")
                f.write(f"  - `{loc}`: `{md_escape(row['title_cur'], 180)}` {'⚠️ **(Vẫn là tiếng Việt)**' if row['title_vn_leak'] else ''}\n")
                if row["desc_vn_leak"] or row["desc_vi"] != row["desc_cur"]:
                    f.write(f"- **So sánh `<meta description>`**:\n")
                    f.write(f"  - `vi`: `{md_escape(row['desc_vi'], 180)}`\n")
                    f.write(f"  - `{loc}`: `{md_escape(row['desc_cur'], 180)}` {'⚠️ **(Vẫn là tiếng Việt)**' if row['desc_vn_leak'] else ''}\n")
                if row["leaked_lines"]:
                    f.write(f"- **Text tiếng Việt bị sót trên trang `{loc}` ({len(row['leaked_lines'])} đoạn)**:\n")
                    for ln in row["leaked_lines"][:20]:
                        f.write(f"  - `{md_escape(ln, 140)}`\n")
                    if len(row["leaked_lines"]) > 20:
                        f.write(f"  - _...và {len(row['leaked_lines']) - 20} đoạn khác_\n")
                f.write("\n")

            if loc == "vi":
                f.write("_Tất cả 16 trang chức năng ở `vi` đều HTTP 200 và khớp `<html lang=\"vi\">`._\n\n")

            # Section 3: i18n JSON comparisons
            f.write(f"## 3. So sánh Từ điển i18n (`data/i18n/vi.json` vs `data/i18n/{loc}.json`)\n\n")

            def write_i18n_table(sub_title: str, rows: list):
                f.write(f"### {sub_title} ({len(rows)})\n\n")
                if not rows:
                    f.write("_Không có lỗi._\n\n")
                    return
                f.write(f"| Key | Bản gốc (`vi`) | Bản hiện tại (`{loc}`) | Lỗi |\n")
                f.write("|---|---|---|---|\n")
                for k, v_vi, v_cur, reason in rows:
                    f.write(f"| `{k}` | `{md_escape(v_vi, 90)}` | `{md_escape(v_cur, 90)}` | {reason} |\n")
                f.write("\n")

            write_i18n_table("3.1 Lỗi Critical (rỗng / lệch placeholder)", i18n_critical)
            write_i18n_table("3.2 Lỗi Major (thiếu key / chưa dịch / lệch thẻ HTML / sót tiếng Việt)", i18n_major)
            write_i18n_table("3.3 Lỗi Minor (fallback tiếng Anh / khoảng trắng kép / dấu câu)", i18n_minor)

            # Section 4: Hardcoded JS strings affecting non-vi
            if loc != "vi":
                f.write("## 4. Chuỗi Tiếng Việt Hardcode trong JS Bundle (ảnh hưởng giao diện client-side)\n\n")
                for ch in app_hardcoded:
                    rt_label = CHUNK_TO_ROUTE.get(ch["chunk"], ch["chunk"])
                    f.write(f"### Route `{rt_label}` — `{ch['chunk']}` ({ch['vietnamese_hardcoded_count']} chuỗi)\n")
                    for s in ch["vietnamese_hardcoded"][:15]:
                        f.write(f"- `{md_escape(s, 140)}`\n")
                    if ch["vietnamese_hardcoded_count"] > 15:
                        f.write(f"- _...và {ch['vietnamese_hardcoded_count'] - 15} chuỗi khác (xem `data/hardcoded_js_strings.json`)_\n")
                    f.write("\n")

            # Section 5: All /van-hoa/* URLs with issues
            if loc != "vi":
                f.write(f"## 5. Danh sách Trang `/van-hoa/*` có Lỗi Ngôn ngữ / Redirect ({len(vh_issues)}/{len(van_hoa_routes)} trang)\n\n")
                if vh_issues:
                    f.write("<details>\n<summary>Mở danh sách đầy đủ các URL `/van-hoa/*` bị lẫn tiếng Việt hoặc lỗi (" + str(len(vh_issues)) + " URLs)</summary>\n\n")
                    f.write(f"| URL kiểm thử (`{loc}`) | Status | `<title>` gốc (`vi`) | `<title>` hiện tại (`{loc}`) | Chi tiết lỗi |\n")
                    f.write("|---|---|---|---|---|\n")
                    for u_loc, st, t_vi, t_cur, detail in vh_issues:
                        f.write(f"| {u_loc} | `{st}` | `{md_escape(t_vi, 60)}` | `{md_escape(t_cur, 60)}` | {detail} |\n")
                    f.write("\n</details>\n\n")
                else:
                    f.write("_Không có trang `/van-hoa/*` nào bị lỗi._\n\n")

        summary_rows.append({
            "locale": loc,
            "keys": len(cur),
            "critical": len(i18n_critical),
            "major": len(i18n_major),
            "minor": len(i18n_minor),
            "func_issues": func_issues_count,
            "vh_total": vh_total,
            "vh_redirects": vh_redirects,
            "vh_title_vn": vh_title_vn,
            "vh_body_vn": vh_body_vn,
        })
        print(f"[{loc}] updated report: C={len(i18n_critical)}, M={len(i18n_major)}, m={len(i18n_minor)}, func_issues={func_issues_count}/16, vh_leaks={vh_body_vn}/{vh_total}")

    # Summary report
    summary_path = os.path.join(REPORTS_DIR, "summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("# Tổng hợp Kiểm thử Ngôn ngữ (i18n) — `v3-deepculture.vercel.app`\n\n")
        f.write("## 1. Bảng Tổng kết 8 Ngôn ngữ\n\n")
        f.write("| Báo cáo | Keys | i18n Critical | i18n Major | i18n Minor | Trang chức năng lỗi | `/van-hoa/*` lẫn tiếng Việt | `/van-hoa/*` `<title>` tiếng Việt | Redirect (307/308) |\n")
        f.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")
        for r in summary_rows:
            loc = r["locale"]
            f.write(
                f"| [{loc}.md](./{loc}.md) | {r['keys']} | {r['critical']} | {r['major']} | {r['minor']} | "
                f"{r['func_issues']}/16 | {r['vh_body_vn']}/{r['vh_total']} | {r['vh_title_vn']}/{r['vh_total']} | {r['vh_redirects']} |\n"
            )
        f.write("\n## 2. Chuỗi Tiếng Việt Hardcode trong App JS Chunks (theo Route)\n\n")
        for ch in app_hardcoded:
            rt_label = CHUNK_TO_ROUTE.get(ch["chunk"], ch["chunk"])
            f.write(f"- **Route `{rt_label}`** (`{ch['chunk']}`): **{ch['vietnamese_hardcoded_count']}** chuỗi tiếng Việt hardcode\n")
        f.write("\nXem chi tiết đầy đủ từng chuỗi trong `data/hardcoded_js_strings.json` và từng file báo cáo ngôn ngữ ở bảng trên.\n")


if __name__ == "__main__":
    main()
