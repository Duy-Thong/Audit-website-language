#!/usr/bin/env python3
"""Apply QA v3 fixes (207 errors + 882 missing real translation bugs) to Markdown reports and all-bugs/*.json."""

import json
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

from dedup_recommendations import is_recommendation_issue, load_cutoffs
from export_consolidated_json import (
    build_summary,
    parse_detail_table_dir,
    parse_hard_check,
)
from render_articles import LOCALE_NAMES, LOCALES, OUT_DIR, SEV_BADGE, SEV_RANK, esc, render_all

XLSX_PATH = Path("/home/antigravity/upload/a4888507-6a16-4595-b73c-7fa583a7882e/review_agy_v3_sai_va_thieu_sach.xlsx")
BUGS_DIR = OUT_DIR / "all-bugs"
DATA_DIR = Path("data/articles/by-slug")
WAVE_FILE = Path("scripts/agy_phase3b/wave_results.json")


def load_xlsx_sheets(path: Path) -> dict[str, list[list[str]]]:
    ns = {
        "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    }
    with zipfile.ZipFile(path) as z:
        ss = [
            "".join(t.text or "" for t in si.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"))
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("main:si", ns)
        ]
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rmap = {rel.attrib["Id"]: rel.attrib["Target"] for rel in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sheets = {}
        for sh in wb.findall(".//main:sheet", ns):
            name = sh.attrib["name"]
            rid = sh.attrib["{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"]
            sroot = ET.fromstring(z.read("xl/" + rmap[rid].lstrip("/")))
            rows = []
            for r in sroot.findall(".//main:sheetData/main:row", ns):
                vals = []
                for c in r.findall("main:c", ns):
                    t = c.attrib.get("t")
                    v = c.find("main:v", ns)
                    if t == "inlineStr":
                        is_el = c.find("main:is", ns)
                        vals.append(
                            "".join(x.text or "" for x in is_el.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t"))
                            if is_el is not None
                            else ""
                        )
                    elif v is not None and v.text is not None:
                        vals.append(ss[int(v.text)] if t == "s" else v.text)
                    else:
                        vals.append("")
                rows.append(vals)
            sheets[name] = rows
    return sheets


def fix_i18n_and_functional(sheets: dict[str, list[list[str]]]) -> tuple[dict, dict]:
    # 1. Fix 3 dropped rows in i18n/restore.md (missing Location column)
    restore_md = OUT_DIR / "i18n" / "restore.md"
    txt = restore_md.read_text(encoding="utf-8")
    fixed_lines = []
    for line in txt.splitlines():
        if "`restore.workspace.shareTitle`" in line and "Metadata `<head>`" not in line:
            line = line.replace(
                "`restore.workspace.shareTitle` | ",
                "`restore.workspace.shareTitle` | Metadata `<head>` của `/dong-chay-thoi-gian` | ",
                1,
            )
        fixed_lines.append(line)
    restore_md.write_text("\n".join(fixed_lines) + "\n", encoding="utf-8")

    i18n_items = parse_detail_table_dir(OUT_DIR / "i18n", "i18n")
    i18n_json = {"summary": build_summary(i18n_items, "source_group"), "issues": i18n_items}
    (BUGS_DIR / "i18n_issues.json").write_text(json.dumps(i18n_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 2. Unify mistranslation -> mistranslated in functional/home.md
    home_md = OUT_DIR / "functional" / "home.md"
    home_txt = home_md.read_text(encoding="utf-8").replace("| `mistranslation` |", "| `mistranslated` |")
    home_md.write_text(home_txt, encoding="utf-8")

    # 3. Append 16 missing CJK diacritic rows to functional/dong-chay-thoi-gian.md
    func_dc_md = OUT_DIR / "functional" / "dong-chay-thoi-gian.md"
    dc_txt = func_dc_md.read_text(encoding="utf-8")
    func_src = json.loads(Path("data/functional/by-slug/dong-chay-thoi-gian.json").read_text(encoding="utf-8"))
    missing_func = sheets["Diem_Thieu_i18n_Func"][2:]
    new_rows = []
    for r in missing_func:
        if len(r) < 7 or r[0] != "functional":
            continue
        loc, fld, err_type, detail, snippet = r[2], r[3], r[4], r[5], r[6]
        m = re.match(r"blocks\[(\d+)\]", fld)
        idx = int(m.group(1)) if m else None
        vi_val = func_src["locales"]["vi"]["blocks"][idx] if idx is not None else snippet
        tgt_val = func_src["locales"][loc]["blocks"][idx] if idx is not None else snippet
        row_str = (
            f"| `{loc}` | 🟠 HIGH | `{fld}` | Danh sách di tích trên `/dong-chay-thoi-gian` "
            f"| {esc(vi_val)} | {esc(tgt_val)} | `{err_type}` "
            f"| {esc(detail)} **→ Gợi ý:** Chuyển tự/dịch tên địa danh sang `{loc}`, không giữ chữ Việt có dấu |"
        )
        if f"| `{loc}` | 🟠 HIGH | `{fld}` |" not in dc_txt:
            new_rows.append(row_str)
    if new_rows:
        dc_txt = dc_txt.rstrip() + "\n" + "\n".join(new_rows) + "\n"
        func_dc_md.write_text(dc_txt, encoding="utf-8")

    func_items = parse_detail_table_dir(OUT_DIR / "functional", "functional")
    func_json = {"summary": build_summary(func_items, "page_slug"), "issues": func_items}
    (BUGS_DIR / "functional_issues.json").write_text(json.dumps(func_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return i18n_json["summary"], func_json["summary"]


def fix_hardcoded_js() -> dict:
    hc = json.loads(Path("data/hardcoded/js_hardcoded.json").read_text(encoding="utf-8"))
    by_str: dict[str, dict] = {}
    skipped_native = 0
    for ch in hc:
        chunk_name = ch.get("chunk", "")
        hint = ch.get("route_hint", "")
        is_app = bool(ch.get("is_app_chunk", False))
        for s in ch.get("vietnamese_hardcoded", []):
            if s.strip() == "Tiếng Việt":
                skipped_native += 1
                continue
            if s not in by_str:
                by_str[s] = {"text": s, "chunks": [chunk_name], "route_hints": [hint], "is_app_chunk": is_app}
            else:
                if chunk_name not in by_str[s]["chunks"]:
                    by_str[s]["chunks"].append(chunk_name)
                if hint not in by_str[s]["route_hints"]:
                    by_str[s]["route_hints"].append(hint)
                by_str[s]["is_app_chunk"] = by_str[s]["is_app_chunk"] or is_app

    unique_list = sorted(by_str.values(), key=lambda x: (-len(x["chunks"]), x["text"]))
    out = {
        "summary": {
            "total_unique_strings": len(unique_list),
            "raw_occurrences_before_dedup": sum(x.get("vietnamese_hardcoded_count", 0) for x in hc),
            "excluded_intentional_native_label": skipped_native,
            "total_chunks": len(hc),
        },
        "unique_strings": unique_list,
    }
    (BUGS_DIR / "hardcoded_js_issues.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out["summary"]


def find_correct_field(src: dict, loc: str, target_snippet: str) -> str | None:
    loc_data = src.get("locales", {}).get(loc, {})
    needle = " ".join((target_snippet or "").split())[:35]
    if not needle:
        return None
    for arr_name in ("blocks", "headings"):
        for idx, val in enumerate(loc_data.get(arr_name, [])):
            if needle in " ".join((val or "").split()):
                return f"{arr_name}[{idx}]"
    for fld in ("title", "description", "h1"):
        val = loc_data.get(fld, "")
        if needle in " ".join((val or "").split()):
            return fld
    return None


def get_vi_snippet(src: dict, fld: str, fallback: str = "") -> str:
    vi = src.get("locales", {}).get("vi", {})
    m = re.match(r"^(blocks|headings)\[(\d+)\]$", fld)
    if m:
        arr = vi.get(m.group(1), [])
        idx = int(m.group(2))
        if idx < len(arr):
            return " ".join((arr[idx] or "").split())[:120]
    if fld in ("title", "description", "h1"):
        return " ".join((vi.get(fld) or "").split())[:120]
    return fallback[:120]


def fix_articles_and_cards(sheets: dict[str, list[list[str]]]) -> tuple[dict, dict]:
    cut_blocks, cut_headings, rec_texts = load_cutoffs()
    raw_results = json.loads(WAVE_FILE.read_text(encoding="utf-8"))

    # Load QA v3 Diem_Sai sets
    sai_rows = sheets["Diem_Sai_Bo_Review_Moi"][2:]
    not_found_keys = set()
    index_mismatch_keys = set()
    for r in sai_rows:
        if len(r) < 5:
            continue
        typ = r[4]
        if typ == "NOT_FOUND":
            slug = r[1].lstrip("/").replace("/", "__")
            not_found_keys.add((slug, r[2], r[3]))
        elif typ == "INDEX_MISMATCH":
            slug = r[1].lstrip("/").replace("/", "__")
            index_mismatch_keys.add((slug, r[2], r[3]))

    # Cache article JSONs
    art_cache: dict[str, dict] = {}
    for p in DATA_DIR.glob("*.json"):
        art_cache[p.stem] = json.loads(p.read_text(encoding="utf-8"))

    main_results: dict[str, list[dict]] = defaultdict(list)
    rec_items: list[tuple[str, dict]] = []
    structural_rec: list[dict] = []

    stats = Counter()

    for raw_slug, issues in sorted(raw_results.items()):
        slug = raw_slug[:-5] if raw_slug.endswith(".json") else raw_slug
        src = art_cache.get(slug, {})
        vi_desc = src.get("locales", {}).get("vi", {}).get("description", "")
        vi_desc_trunc = vi_desc.endswith("...") or vi_desc.endswith("…")

        for it in issues:
            loc = it.get("locale", "")
            fld = str(it.get("field", ""))

            # 1. Remove 123 TRUNCATED_DESC_FP
            if fld == "description" and vi_desc_trunc:
                stats["removed_trunc_desc"] += 1
                continue

            # 2. Remove 3 NOT_FOUND
            if (slug, loc, fld) in not_found_keys:
                stats["removed_not_found"] += 1
                continue

            # 3. Fix 72 INDEX_MISMATCH
            if (slug, loc, fld) in index_mismatch_keys and src:
                new_fld = find_correct_field(src, loc, it.get("target_text", ""))
                if new_fld:
                    it = dict(it)
                    it["field"] = new_fld
                    fld = new_fld
                    stats["fixed_index_mismatch"] += 1
                else:
                    stats["removed_unresolvable_index"] += 1
                    continue

            # 4. Separate recommendation cards vs main body
            # Note: MISCLASSIFIED_BODY_TO_CARD (banh-cuon-canh-cao-bang... ko/zh headings) -> keep in main
            is_misclassified_body = (
                slug == "van-hoa__cao-bang__banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc"
                and fld == "headings"
                and loc in ("ko", "zh")
            )
            if not is_misclassified_body and is_recommendation_issue(slug, it, cut_blocks, cut_headings, rec_texts):
                if it.get("error_type") == "array_length_mismatch":
                    structural_rec.append({
                        "slug": slug,
                        "route": src.get("route", "/" + slug.replace("__", "/")),
                        **it,
                    })
                else:
                    rec_items.append((slug, it))
            else:
                main_results[slug].append(it)

    # 5. Add 190 missing main-body issues from Diem_Thieu_ThanBai_Nang (23) + Diem_Thieu_ThanBai_CJK (167)
    existing_keys = set()
    for slug, lst in main_results.items():
        for it in lst:
            existing_keys.add((slug, it["locale"], it["field"], it["error_type"]))

    for sheet_name in ("Diem_Thieu_ThanBai_Nang", "Diem_Thieu_ThanBai_CJK"):
        for r in sheets[sheet_name][2:]:
            if len(r) < 7:
                continue
            slug, _, loc, fld, err_type, detail, snippet = r[:7]
            if (slug, loc, fld, err_type) in existing_keys:
                continue
            src = art_cache.get(slug, {})
            vi_txt = get_vi_snippet(src, fld, snippet)
            tgt_txt = " ".join((snippet or "").split())[:120]
            sev = "HIGH" if sheet_name == "Diem_Thieu_ThanBai_Nang" else "MEDIUM"
            sug = (
                "Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu."
            )
            main_results[slug].append({
                "locale": loc,
                "field": fld,
                "vi_text": vi_txt,
                "target_text": tgt_txt,
                "severity": sev,
                "error_type": err_type,
                "reason": detail,
                "suggestion": sug,
            })
            existing_keys.add((slug, loc, fld, err_type))
            stats[f"added_{sheet_name}"] += 1

    # Remove empty slugs
    main_results = {k: v for k, v in sorted(main_results.items()) if v}

    # Re-render articles/*.md and articles_semantic_index.md
    art_dir = OUT_DIR / "articles"
    if art_dir.exists():
        shutil.rmtree(art_dir)
    render_all(main_results, 667, "Hoàn thành 667/667 bài (đã làm sạch QA v3)")

    # Write all-bugs/articles_semantic_issues.json
    sem_articles = {}
    all_main_issues = []
    for slug, lst in sorted(main_results.items()):
        src = art_cache.get(slug, {})
        route = src.get("route", "/" + slug.replace("__", "/"))
        vi_title = " ".join((src.get("locales", {}).get("vi", {}).get("title") or "").split())
        sorted_lst = sorted(lst, key=lambda x: (SEV_RANK.get(x["severity"], 9), x["locale"], x["field"]))
        sem_articles[slug] = {"route": route, "vi_title": vi_title, "issues": sorted_lst}
        all_main_issues.extend(sorted_lst)

    main_sev = Counter(it["severity"] for it in all_main_issues)
    sem_summary = {
        "articles_with_issues": len(sem_articles),
        "total_issues": len(all_main_issues),
        "by_severity": dict(sorted(main_sev.items(), key=lambda x: SEV_RANK.get(x[0], 9))),
    }
    (BUGS_DIR / "articles_semantic_issues.json").write_text(
        json.dumps({"summary": sem_summary, "articles": sem_articles}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # 6. Deduplicate recommendation cards + add 676 missing from Sheet 6
    rec_grouped: dict[tuple[str, str, str], dict] = {}
    for slug, it in rec_items:
        src = art_cache.get(slug, {})
        route = src.get("route", "/" + slug.replace("__", "/"))
        loc = it.get("locale", "")
        vt = " ".join((it.get("vi_text") or "").split())
        tt = " ".join((it.get("target_text") or "").split())
        key = (loc, vt, tt)
        if key not in rec_grouped:
            rec_grouped[key] = {
                "locale": loc,
                "severity": it.get("severity", "MEDIUM"),
                "vi_text": vt,
                "target_text": tt,
                "error_type": it.get("error_type", ""),
                "reason": it.get("reason", ""),
                "suggestion": it.get("suggestion", ""),
                "routes": [route],
            }
        else:
            if SEV_RANK.get(it.get("severity", "MEDIUM"), 9) < SEV_RANK.get(rec_grouped[key]["severity"], 9):
                rec_grouped[key]["severity"] = it.get("severity", "MEDIUM")
            if route not in rec_grouped[key]["routes"]:
                rec_grouped[key]["routes"].append(route)

    for r in sheets["Diem_Thieu_TheDeXuat_LocTrung"][2:]:
        if len(r) < 7:
            continue
        loc, err_type, vt, tt, detail, rep_cnt_str, sample_url = r[:7]
        vt_c = " ".join((vt or "").split())
        tt_c = " ".join((tt or "").split())
        key = (loc, vt_c, tt_c)
        if key in rec_grouped:
            continue
        sample_route = "/" + sample_url.split(f"/{loc}/", 1)[-1] if f"/{loc}/" in sample_url else sample_url
        sev = "HIGH" if err_type == "glossary_mismatch" else "MEDIUM"
        sug = (
            f"Đồng bộ theo chuẩn H1 bài đích ({detail.split('chuẩn=')[-1].strip()})"
            if "chuẩn=" in detail
            else f"Dịch/chuyển tự thẻ đề xuất sang `{loc}`, bỏ chữ Việt có dấu."
        )
        rec_grouped[key] = {
            "locale": loc,
            "severity": sev,
            "vi_text": vt_c,
            "target_text": tt_c,
            "error_type": err_type,
            "reason": detail,
            "suggestion": sug,
            "routes": [sample_route],
            "repeat_count_override": int(rep_cnt_str) if str(rep_cnt_str).isdigit() else 1,
        }
        stats["added_rec_cards"] += 1

    rec_list = sorted(
        rec_grouped.values(),
        key=lambda x: (
            SEV_RANK.get(x["severity"], 9),
            -(x.get("repeat_count_override") or len(x["routes"])),
            x["locale"],
            x["vi_text"],
        ),
    )
    for row in rec_list:
        row["repeat_count"] = row.pop("repeat_count_override", None) or len(row["routes"])

    rec_sev = Counter(x["severity"] for x in rec_list)
    rec_summary = {
        "unique_issues": len(rec_list),
        "structural_mismatches_separated": len(structural_rec),
        "by_severity": dict(sorted(rec_sev.items(), key=lambda x: SEV_RANK.get(x[0], 9))),
    }
    (BUGS_DIR / "recommendation_cards_issues.json").write_text(
        json.dumps(
            {"summary": rec_summary, "issues": rec_list, "structural_mismatches": structural_rec},
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    # Re-render recommendation_cards_semantic.md
    md_lines = [
        "# Báo cáo Lỗi Ngữ Nghĩa Phần Thẻ Đề Xuất (Đã Gộp Trùng & Bổ Sung QA v3)",
        "",
        f"- **Tổng lỗi duy nhất:** `{len(rec_list)}` lỗi (`{rec_sev.get('HIGH',0)}` HIGH, `{rec_sev.get('MEDIUM',0)}` MEDIUM, `{rec_sev.get('LOW',0)}` LOW)",
        f"- **Lỗi thiếu số lượng thẻ theo trang (tách riêng):** `{len(structural_rec)}` dòng",
        "",
        "| Locale | Mức độ | Số bài lặp | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa | Route mẫu |",
        "|---|---|---:|---|---|---|---|---|---|",
    ]
    for row in rec_list:
        sr = ", ".join(f"`{rt}`" for rt in row["routes"][:3])
        if row["repeat_count"] > len(row["routes"][:3]):
            sr += f" (+{row['repeat_count'] - len(row['routes'][:3])})"
        md_lines.append(
            f"| `{row['locale']}` | {SEV_BADGE.get(row['severity'], row['severity'])} | {row['repeat_count']} "
            f"| {esc(row['vi_text'])} | {esc(row['target_text'])} | `{row['error_type']}` "
            f"| {esc(row['reason'], 200)} | {esc(row['suggestion'], 200)} | {sr} |"
        )
    (OUT_DIR / "recommendation_cards_semantic.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print("Stats:", dict(stats))
    return sem_summary, rec_summary


def update_docs(i18n_sum: dict, func_sum: dict, hc_sum: dict, sem_sum: dict, rec_sum: dict) -> None:
    ahc = json.loads((BUGS_DIR / "articles_hard_check.json").read_text(encoding="utf-8"))["summary"]
    total_bugs = (
        hc_sum["total_unique_strings"]
        + i18n_sum["total_rows"]
        + func_sum["total_rows"]
        + (ahc["redirect_missing"] + ahc["untranslated_body"] + ahc["missing_metadata_only"] + ahc["partial_untranslated"])
        + sem_sum["total_issues"]
        + rec_sum["unique_issues"]
        + rec_sum["structural_mismatches_separated"]
    )
    readme = f"""# Tất Cả Lỗi Cần Fix (Deep Culture i18n & Content Audit — Đã làm sạch QA v3)

Dev chỉ cần check các file JSON trong thư mục này để xử lý toàn bộ lỗi (**{total_bugs:,} đầu mục**), không cần mở từng thư mục `articles/`, `i18n/` hay `functional/`.

| File | Phạm vi | Số lượng lỗi | Ghi chú |
|---|---|---:|---|
| [hardcoded_js_issues.json](hardcoded_js_issues.json) | Chuỗi tiếng Việt hardcode trong JS | `{hc_sum['total_unique_strings']}` chuỗi duy nhất | Đã gộp trùng từ 755 và bỏ nhãn `'Tiếng Việt'` |
| [i18n_issues.json](i18n_issues.json) | Từ điển i18n (7 nhóm) | `{i18n_sum['total_rows']}` dòng (`{i18n_sum['by_severity'].get('HIGH',0)}` HIGH, `{i18n_sum['by_severity'].get('MEDIUM',0)}` MED, `{i18n_sum['by_severity'].get('LOW',0)}` LOW) | Đã khôi phục 3 key `restore.workspace.shareTitle` |
| [functional_issues.json](functional_issues.json) | 9 trang chức năng | `{func_sum['total_rows']}` dòng (`{func_sum['by_severity'].get('CRITICAL',0)}` CRIT, `{func_sum['by_severity'].get('HIGH',0)}` HIGH) | Đã bổ sung 16 lỗi `/dong-chay-thoi-gian` & chuẩn hóa nhãn |
| [articles_hard_check.json](articles_hard_check.json) | Lỗi cứng 668 bài viết (3a) | `1` redirect, `72` chưa dịch, `78` sót meta, `51` sót đoạn | Ưu tiên fix trước khi sửa ngữ nghĩa |
| [articles_semantic_issues.json](articles_semantic_issues.json) | Ngữ nghĩa nội dung chính bài viết (3b) | `{sem_sum['articles_with_issues']}` bài / `{sem_sum['total_issues']}` lỗi (`{sem_sum['by_severity'].get('HIGH',0)}` HIGH, `{sem_sum['by_severity'].get('MEDIUM',0)}` MED, `{sem_sum['by_severity'].get('LOW',0)}` LOW) | Đã bỏ 123 FP desc cắt `...`, sửa index & thêm 190 lỗi CJK/EN |
| [recommendation_cards_issues.json](recommendation_cards_issues.json) | Thẻ đề xuất cuối trang (đã gộp trùng) | `{rec_sum['unique_issues']}` lỗi thẻ + `{rec_sum['structural_mismatches_separated']}` lỗi độ dài mảng | Đã bổ sung 676 lỗi CJK/lệch chuẩn H1 |
"""
    (BUGS_DIR / "README.md").write_text(readme, encoding="utf-8")

    # Update articles_semantic_index.md note
    sem_idx = OUT_DIR / "articles_semantic_index.md"
    st = sem_idx.read_text(encoding="utf-8")
    note = (
        f"\n- **Lỗi phần thẻ đề xuất cuối trang (đã tách & gộp trùng QA v3):** "
        f"[recommendation_cards_semantic.md](recommendation_cards_semantic.md) "
        f"(`{rec_sum['unique_issues']}` lỗi duy nhất + `{rec_sum['structural_mismatches_separated']}` lỗi độ dài mảng)\n"
    )
    if "recommendation_cards_semantic.md" not in st:
        st = st.replace("\n| Bài viết (`route`)", note + "\n| Bài viết (`route`)", 1)
        sem_idx.write_text(st, encoding="utf-8")

    # Update INDEX.md
    idx_path = OUT_DIR / "INDEX.md"
    idx_txt = idx_path.read_text(encoding="utf-8")
    marker_start = "## Thư mục tổng hợp tất cả lỗi cần fix"
    marker_next = "\n## Tổng quan theo giai đoạn"
    if marker_start in idx_txt and marker_next in idx_txt:
        i1 = idx_txt.index(marker_start)
        i2 = idx_txt.index(marker_next)
        new_sec = f"""## Thư mục tổng hợp tất cả lỗi cần fix (khuyên dùng cho Dev — QA v3)

👉 Xem thư mục **[all-bugs/](all-bugs/README.md)** — chứa toàn bộ 6 file JSON đã làm sạch & khử trùng (**{total_bugs:,} đầu mục**):
- [all-bugs/hardcoded_js_issues.json](all-bugs/hardcoded_js_issues.json) — {hc_sum['total_unique_strings']} chuỗi hardcode duy nhất
- [all-bugs/i18n_issues.json](all-bugs/i18n_issues.json) — {i18n_sum['total_rows']} lỗi i18n
- [all-bugs/functional_issues.json](all-bugs/functional_issues.json) — {func_sum['total_rows']} lỗi 9 trang chức năng
- [all-bugs/articles_hard_check.json](all-bugs/articles_hard_check.json) — lỗi cứng bài viết (1 redirect, 72 chưa dịch, 78 sót metadata, 51 sót đoạn)
- [all-bugs/articles_semantic_issues.json](all-bugs/articles_semantic_issues.json) — {sem_sum['total_issues']} lỗi ngữ nghĩa nội dung chính ({sem_sum['articles_with_issues']} bài)
- [all-bugs/recommendation_cards_issues.json](all-bugs/recommendation_cards_issues.json) — {rec_sum['unique_issues']} lỗi thẻ đề xuất đã gộp trùng (+{rec_sum['structural_mismatches_separated']} lỗi độ dài mảng)
"""
        idx_txt = idx_txt[:i1] + new_sec + idx_txt[i2:]

    marker_rec = "- **Lỗi phần thẻ đề xuất cuối trang"
    if marker_rec in idx_txt:
        idx_txt = idx_txt[: idx_txt.index(marker_rec)] + (
            f"- **Lỗi phần thẻ đề xuất cuối trang (đã tách & gộp trùng QA v3):** "
            f"[recommendation_cards_semantic.md](recommendation_cards_semantic.md) "
            f"(`{rec_sum['unique_issues']}` lỗi duy nhất: `{rec_sum['by_severity'].get('HIGH',0)}` HIGH, "
            f"`{rec_sum['by_severity'].get('MEDIUM',0)}` MEDIUM, `{rec_sum['by_severity'].get('LOW',0)}` LOW)\n"
        )
    idx_path.write_text(idx_txt, encoding="utf-8")


def main() -> None:
    sheets = load_xlsx_sheets(XLSX_PATH)
    i18n_sum, func_sum = fix_i18n_and_functional(sheets)
    hc_sum = fix_hardcoded_js()
    sem_sum, rec_sum = fix_articles_and_cards(sheets)
    update_docs(i18n_sum, func_sum, hc_sum, sem_sum, rec_sum)
    print("i18n:", i18n_sum)
    print("functional:", func_sum)
    print("hardcoded_js:", hc_sum)
    print("articles_semantic:", sem_sum)
    print("rec_cards:", rec_sum)


if __name__ == "__main__":
    main()
