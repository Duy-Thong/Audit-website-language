#!/usr/bin/env python3
"""Consolidate all audit reports into 3 JSON files: i18n_issues.json, functional_issues.json, articles_issues.json."""

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import ARTICLES_BY_SLUG_DIR as DATA_DIR, BUGS_DIR, OUT_DIR, WAVE_FILE
from dedup_recommendations import is_recommendation_issue, load_cutoffs
from render_articles import SEV_RANK


def split_md_row(line: str) -> list[str]:
    parts = re.split(r"(?<!\\)\|", line.strip())
    if parts and parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return [p.strip().replace("\\|", "|") for p in parts]


def clean_code(s: str) -> str:
    s = s.strip()
    if s.startswith("`") and s.endswith("`") and len(s) >= 2:
        return s[1:-1]
    return s


def parse_severity(s: str) -> str:
    for lvl in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "OK"):
        if lvl in s:
            return lvl
    return s.strip()


def parse_locales(s: str) -> list[str]:
    return [clean_code(x) for x in s.split(",") if clean_code(x)]


def parse_reason_suggestion(s: str) -> tuple[str, str]:
    marker = "**→ Gợi ý:**"
    if marker in s:
        reason, sug = s.split(marker, 1)
        return reason.strip(), sug.strip()
    return s.strip(), ""


def parse_detail_table_dir(folder: Path, kind: str) -> list[dict]:
    items = []
    for md_path in sorted(folder.glob("*.md")):
        name = md_path.stem
        text = md_path.read_text(encoding="utf-8")
        route = ""
        m_route = re.search(r"- \*\*Route:\*\* `([^`]+)`", text)
        if m_route:
            route = m_route.group(1)

        in_detail = False
        for line in text.splitlines():
            if line.startswith("## Chi tiết lỗi"):
                in_detail = True
                continue
            if not in_detail or not line.startswith("|"):
                continue
            cols = split_md_row(line)
            if len(cols) != 8 or cols[0] == "Locale" or set(cols[0]) <= {"-"}:
                continue
            reason, suggestion = parse_reason_suggestion(cols[7])
            fld_or_key = clean_code(cols[2])
            for loc in parse_locales(cols[0]):
                item = {
                    "locale": loc,
                    "field": fld_or_key,
                    "vi_text": cols[4],
                    "target_text": cols[5],
                    "severity": parse_severity(cols[1]),
                    "error_type": clean_code(cols[6]),
                    "reason": reason,
                    "suggestion": suggestion,
                    "source_group" if kind == "i18n" else "page_slug": name,
                    **({"key": fld_or_key} if kind == "i18n" else {"route": route}),
                    "location": cols[3],
                }
                items.append(item)
    return items


def build_summary(items: list[dict], group_field: str) -> dict:
    by_sev = Counter(it["severity"] for it in items)
    by_group = Counter(it[group_field] for it in items)
    by_err = Counter(it["error_type"] for it in items)
    return {
        "total_issues": len(items),
        "by_severity": dict(sorted(by_sev.items(), key=lambda x: SEV_RANK.get(x[0], 9))),
        f"by_{group_field}": dict(sorted(by_group.items())),
        "by_error_type": dict(by_err.most_common()),
    }


def parse_hard_check(md_path: Path) -> dict:
    text = md_path.read_text(encoding="utf-8")
    sections = {"redirect_missing": [], "untranslated_body": [], "missing_metadata_only": [], "partial_untranslated": []}
    cur = None
    for line in text.splitlines():
        if line.startswith("## 2."):
            cur = "redirect_missing"
            continue
        if line.startswith("## 3."):
            cur = "untranslated_body"
            continue
        if line.startswith("## 4."):
            cur = "missing_metadata_only"
            continue
        if line.startswith("## 5."):
            cur = "partial_untranslated"
            continue
        if not cur or not line.startswith("|"):
            continue
        cols = split_md_row(line)
        if not cols or cols[0] in ("#", "Route") or set(cols[0].replace(":", "")) <= {"-"}:
            continue
        if cur == "redirect_missing" and len(cols) >= 3:
            sections[cur].append({
                "route": clean_code(cols[0]),
                "vi_title": cols[1],
                "locales": parse_locales(cols[2]),
            })
        elif cur in ("untranslated_body", "missing_metadata_only", "partial_untranslated") and len(cols) >= 4:
            sections[cur].append({
                "route": clean_code(cols[1]),
                "vi_title": cols[2],
                "details": cols[3],
            })
    return sections


def build_articles_json() -> dict:
    cut_blocks, cut_headings, rec_texts = load_cutoffs()
    raw_results = json.loads(WAVE_FILE.read_text(encoding="utf-8"))

    semantic_main: dict[str, dict] = {}
    rec_grouped: dict[tuple[str, str, str], dict] = {}
    rec_raw_count = 0

    for raw_slug, issues in sorted(raw_results.items()):
        slug = raw_slug[:-5] if raw_slug.endswith(".json") else raw_slug
        data_file = DATA_DIR / f"{slug}.json"
        if data_file.exists():
            src = json.loads(data_file.read_text(encoding="utf-8"))
            route = src.get("route", "/" + slug.replace("__", "/"))
            vi_title = " ".join((src.get("locales", {}).get("vi", {}).get("title") or "").split())
        else:
            route = "/" + slug.replace("__", "/")
            vi_title = slug

        kept = []
        for it in issues:
            if is_recommendation_issue(slug, it, cut_blocks, cut_headings, rec_texts):
                rec_raw_count += 1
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
            else:
                kept.append(it)

        if kept:
            semantic_main[slug] = {
                "route": route,
                "vi_title": vi_title,
                "issues": sorted(kept, key=lambda x: (SEV_RANK.get(x["severity"], 9), x["locale"], x["field"])),
            }

    rec_list = sorted(
        rec_grouped.values(),
        key=lambda x: (SEV_RANK.get(x["severity"], 9), -len(x["routes"]), x["locale"], x["vi_text"]),
    )
    for r in rec_list:
        r["repeat_count"] = len(r["routes"])

    hard_check = parse_hard_check(OUT_DIR / "articles_hard_check.md")

    main_all = [it for v in semantic_main.values() for it in v["issues"]]
    main_sev = Counter(it["severity"] for it in main_all)
    rec_sev = Counter(it["severity"] for it in rec_list)

    return {
        "summary": {
            "total_articles_audited": 668,
            "hard_check": {k: len(v) for k, v in hard_check.items()},
            "semantic_main": {
                "articles_with_issues": len(semantic_main),
                "total_issues": len(main_all),
                "by_severity": dict(sorted(main_sev.items(), key=lambda x: SEV_RANK.get(x[0], 9))),
            },
            "recommendation_cards": {
                "raw_duplicate_issues": rec_raw_count,
                "unique_issues": len(rec_list),
                "by_severity": dict(sorted(rec_sev.items(), key=lambda x: SEV_RANK.get(x[0], 9))),
            },
        },
        "hard_check": hard_check,
        "semantic_main": semantic_main,
        "recommendation_cards": rec_list,
    }


def main() -> None:
    BUGS_DIR.mkdir(parents=True, exist_ok=True)

    i18n_items = parse_detail_table_dir(OUT_DIR / "i18n", "i18n")
    i18n_json = {
        "summary": build_summary(i18n_items, "source_group"),
        "issues": i18n_items,
    }
    (BUGS_DIR / "i18n_issues.json").write_text(json.dumps(i18n_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    func_items = parse_detail_table_dir(OUT_DIR / "functional", "functional")
    func_json = {
        "summary": build_summary(func_items, "page_slug"),
        "issues": func_items,
    }
    (BUGS_DIR / "functional_issues.json").write_text(json.dumps(func_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    articles_json = build_articles_json()
    sem_sum = articles_json["summary"]["semantic_main"]
    sem_out = {
        "summary": {
            "articles_with_issues": sem_sum["articles_with_issues"],
            "total_issues": sem_sum["total_issues"],
            "by_severity": sem_sum["by_severity"],
        },
        "articles": articles_json["semantic_main"],
    }
    (BUGS_DIR / "articles_semantic_issues.json").write_text(json.dumps(sem_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    rec_list = articles_json["recommendation_cards"]
    rec_sum = articles_json["summary"]["recommendation_cards"]
    rec_out = {
        "summary": {
            "total_issues": len(rec_list),
            "unique_issues": len(rec_list),
            "by_severity": rec_sum["by_severity"],
        },
        "issues": rec_list,
    }
    (BUGS_DIR / "recommendation_cards_issues.json").write_text(json.dumps(rec_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    hard_out = {
        "summary": {
            "total_articles_audited": articles_json["summary"]["total_articles_audited"],
            **articles_json["summary"]["hard_check"],
        },
        **articles_json["hard_check"],
    }
    (BUGS_DIR / "articles_hard_check.json").write_text(json.dumps(hard_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("Exported unified all-bugs/*.json:")
    print("  i18n_issues.json:", i18n_json["summary"])
    print("  functional_issues.json:", func_json["summary"])
    print("  articles_semantic_issues.json:", sem_out["summary"])
    print("  recommendation_cards_issues.json:", rec_out["summary"])


if __name__ == "__main__":
    main()
