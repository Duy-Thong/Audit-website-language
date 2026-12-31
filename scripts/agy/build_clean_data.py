#!/usr/bin/env python3
"""Build a clean, DB-ready dataset in clean-data/ without modifying data/."""

import argparse
import copy
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import (
    ALL_LOCALES,
    ARTICLES_BY_SLUG_DIR,
    FUNCTIONAL_BY_SLUG_DIR,
    I18N_DIR,
    REPO_ROOT,
    SOURCE_LOCALE,
    TARGET_LOCALES,
)

CLEAN_DIR = REPO_ROOT / "clean-data"
DEFAULT_BUGS_DIR = REPO_ROOT / "audit-reports" / "all-bugs"
MISSING_BATCHES_FILE = REPO_ROOT / "scripts" / "agy" / "clean_missing_batches.json"
BATCH_SIZE = 20


def _flatten_keys(obj: dict, prefix: str = "") -> dict[str, str]:
    out: dict[str, str] = {}
    for k, v in obj.items():
        p = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            out.update(_flatten_keys(v, p))
        else:
            out[p] = "" if v is None else str(v)
    return out


def _set_nested(obj: dict, dot_key: str, val: str) -> bool:
    parts = dot_key.split(".")
    cur = obj
    for p in parts[:-1]:
        if not isinstance(cur, dict) or p not in cur:
            return False
        cur = cur[p]
    if isinstance(cur, dict) and parts[-1] in cur:
        cur[parts[-1]] = val
        return True
    return False


def _clean_locale_payload(loc_data: dict) -> dict:
    return {
        "title": (loc_data.get("title") or "").strip(),
        "description": (loc_data.get("description") or "").strip(),
        "h1": (loc_data.get("h1") or "").strip(),
        "headings": [h.strip() for h in (loc_data.get("headings") or []) if isinstance(h, str)],
        "blocks": [b.strip() for b in (loc_data.get("blocks") or []) if isinstance(b, str)],
    }


def _parse_article_meta(slug: str, route: str) -> tuple[str, str | None]:
    parts = [p for p in route.strip("/").split("/") if p]
    category = parts[0] if parts else "unknown"
    province = parts[1] if category == "van-hoa" and len(parts) >= 3 else None
    return category, province


def _smart_replace(cur: str, target: str, suggestion: str) -> str | None:
    if cur == target or not target:
        return suggestion
    t_clean = target[:-3].rstrip() if target.endswith("...") else target
    # If target is a truncated prefix of cur (e.g. old 120-char cap or '...' suffix), replace full string
    if len(t_clean) >= 35 and cur.startswith(t_clean):
        if target.endswith("...") or (len(cur) - len(t_clean) <= 60 and len(suggestion) >= len(t_clean)):
            return suggestion
    if target in cur:
        return cur.replace(target, suggestion, 1)
    if t_clean != target and len(t_clean) >= 35 and t_clean in cur:
        idx = cur.find(t_clean)
        return cur[:idx] + suggestion
    return None


def _replace_in_list(arr: list[str], target: str, suggestion: str, idx: int | None = None) -> bool:
    if idx is not None and 0 <= idx < len(arr):
        res = _smart_replace(arr[idx], target, suggestion)
        if res is not None:
            arr[idx] = res
            return True
    for i, val in enumerate(arr):
        if val == target:
            arr[i] = suggestion
            return True
    if target:
        for i, val in enumerate(arr):
            res = _smart_replace(val, target, suggestion)
            if res is not None:
                arr[i] = res
                return True
    return False


def _apply_text_issue(loc_obj: dict, field: str, target: str, suggestion: str) -> bool:
    if not suggestion or suggestion == "NO-OP":
        return False
    if "," in field:
        any_ok = False
        for sub_f in (x.strip() for x in field.split(",") if x.strip()):
            if _apply_text_issue(loc_obj, sub_f, target, suggestion):
                any_ok = True
        return any_ok
    if field in ("title", "description", "h1"):
        res = _smart_replace(loc_obj.get(field, ""), target, suggestion)
        if res is not None:
            loc_obj[field] = res
            return True
        return False

    m = re.match(r"^(blocks|headings)\[(\d+)\]$", field)
    if m:
        key, idx = m.group(1), int(m.group(2))
        return _replace_in_list(loc_obj.get(key, []), target, suggestion, idx=idx)

    if field in ("blocks", "headings"):
        return _replace_in_list(loc_obj.get(field, []), target, suggestion, idx=None)
    return False


def _build_tail_markers(i18n_data: dict[str, dict]) -> dict[str, tuple[list[str], list[str], list[str]]]:
    """Return per-locale (exact_markers, prefix_markers, suffix_markers) for trailing widgets."""
    out: dict[str, tuple[list[str], list[str], list[str]]] = {}
    for loc, d in i18n_data.items():
        vh = d.get("vanHoa", {}).get("detail", {})
        kc = d.get("keChuyen", {})
        exacts = [
            (vh.get("nearbyHeading") or "").strip().lower(),
            (vh.get("relatedArticles") or "").strip().lower(),
            (kc.get("relatedArticlesHeading") or "").strip().lower(),
        ]
        exacts = [x for x in exacts if x]
        prefixes, suffixes = [], []
        emp = (vh.get("exploreMoreProvince") or "").strip()
        if "{province}" in emp:
            pre, suf = (x.strip().lower() for x in emp.split("{province}", 1))
            if len(pre) >= 4:
                prefixes.append(pre)
            if len(suf) >= 4:
                suffixes.append(suf)
        out[loc] = (exacts, prefixes, suffixes)
    return out


def _strip_recommendation_tail(loc_obj: dict, loc: str, markers: dict[str, tuple[list[str], list[str], list[str]]]) -> None:
    exacts = set()
    prefixes, suffixes = [], []
    for k in (loc, SOURCE_LOCALE):
        ex, pr, su = markers.get(k, ([], [], []))
        exacts.update(ex)
        prefixes.extend(pr)
        suffixes.extend(su)

    def _cut_index(arr: list[str]) -> int | None:
        start = max(0, len(arr) - 20)
        for i in range(start, len(arr)):
            s = arr[i].strip().lower()
            if s in exacts or any(s.startswith(p) for p in prefixes) or any(s.endswith(sf) for sf in suffixes):
                return i
        return None

    for key in ("headings", "blocks"):
        arr = loc_obj.get(key, [])
        idx = _cut_index(arr)
        if idx is not None:
            loc_obj[key] = arr[:idx]


def _is_untranslated(vi_obj: dict, loc_obj: dict | None, raw_status: int | str | None) -> str | None:
    if loc_obj is None:
        return "missing_locale"
    status_code = int(raw_status) if str(raw_status).isdigit() else None
    if status_code and status_code >= 300:
        return f"http_{status_code}"
    vi_blocks = vi_obj.get("blocks", [])
    loc_blocks = loc_obj.get("blocks", [])
    if vi_blocks and not loc_blocks:
        return "empty_blocks"
    if not loc_obj.get("title") and vi_obj.get("title"):
        return "empty_title"
    vi_long = [b for b in vi_blocks if len(b) > 20]
    if vi_long:
        vi_set = set(vi_long)
        loc_long = [b for b in loc_blocks if len(b) > 20]
        common = [b for b in loc_long if b in vi_set]
        if len(common) >= max(1, len(vi_long) * 0.5) or sum(1 for b in common if len(b) > 40) >= 3:
            return "untranslated_body"
    if (
        (len(vi_obj.get("title", "")) > 15 and loc_obj.get("title") == vi_obj.get("title"))
        or (len(vi_obj.get("h1", "")) > 15 and loc_obj.get("h1") == vi_obj.get("h1"))
    ):
        return "untranslated_meta"
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description="Build clean, DB-ready dataset in clean-data/.")
    ap.add_argument("--bugs-dir", default=str(DEFAULT_BUGS_DIR), help="Directory with merged all-bugs/*.json")
    ap.add_argument("--out-dir", default=str(CLEAN_DIR), help="Output clean-data directory")
    args = ap.parse_args()

    bugs_dir = Path(args.bugs_dir)
    out_dir = Path(args.out_dir)
    for sub in ("i18n", "functional", "articles"):
        (out_dir / sub).mkdir(parents=True, exist_ok=True)

    # 1. Build & patch i18n
    i18n_data: dict[str, dict] = {}
    for loc in ALL_LOCALES:
        src = I18N_DIR / f"{loc}.json"
        i18n_data[loc] = json.loads(src.read_text(encoding="utf-8")) if src.exists() else {}

    i18n_patched = 0
    i18n_bugs_file = bugs_dir / "i18n_issues.json"
    if i18n_bugs_file.exists():
        for it in json.loads(i18n_bugs_file.read_text(encoding="utf-8")).get("issues", []):
            loc = it.get("locale", "")
            if loc in i18n_data and it.get("suggestion"):
                if _set_nested(i18n_data[loc], it["key"], it["suggestion"]):
                    i18n_patched += 1

    vi_flat = _flatten_keys(i18n_data.get(SOURCE_LOCALE, {}))
    i18n_missing: list[dict] = []
    for loc in ALL_LOCALES:
        (out_dir / "i18n" / f"{loc}.json").write_text(
            json.dumps(i18n_data[loc], ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        if loc == SOURCE_LOCALE:
            continue
        loc_flat = _flatten_keys(i18n_data[loc])
        missing_keys = [k for k, v in vi_flat.items() if k not in loc_flat or (v and not loc_flat[k])]
        if missing_keys:
            i18n_missing.append({"locale": loc, "missing_keys": missing_keys})

    # 2. Build & patch functional
    func_bugs_by_slug: dict[str, list[dict]] = {}
    func_bugs_file = bugs_dir / "functional_issues.json"
    if func_bugs_file.exists():
        for it in json.loads(func_bugs_file.read_text(encoding="utf-8")).get("issues", []):
            func_bugs_by_slug.setdefault(it["page_slug"], []).append(it)

    func_patched = 0
    func_missing: list[dict] = []
    func_count = 0
    for src in sorted(FUNCTIONAL_BY_SLUG_DIR.glob("*.json")):
        slug = src.stem
        raw = json.loads(src.read_text(encoding="utf-8"))
        raw_locs = raw.get("locales", {})
        clean_locs = {loc: _clean_locale_payload(v) for loc, v in raw_locs.items() if isinstance(v, dict)}
        for it in func_bugs_by_slug.get(slug, []):
            loc = it.get("locale", "")
            if loc in clean_locs and _apply_text_issue(
                clean_locs[loc], it.get("field", ""), it.get("target_text", ""), it.get("suggestion", "")
            ):
                func_patched += 1

        vi_obj = clean_locs.get(SOURCE_LOCALE, {})
        miss_locs = []
        for loc in TARGET_LOCALES:
            raw_status = raw_locs.get(loc, {}).get("status") if isinstance(raw_locs.get(loc), dict) else None
            reason = _is_untranslated(vi_obj, clean_locs.get(loc), raw_status)
            if reason:
                miss_locs.append({"locale": loc, "reason": reason})
        if miss_locs:
            func_missing.append({"slug": slug, "route": raw.get("route", ""), "missing": miss_locs})

        out_obj = {"slug": slug, "route": raw.get("route", ""), "locales": clean_locs}
        (out_dir / "functional" / f"{slug}.json").write_text(
            json.dumps(out_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        func_count += 1

    tail_markers = _build_tail_markers(i18n_data)

    # 3. Build & patch articles
    art_bugs_by_slug: dict[str, list[dict]] = {}
    art_bugs_file = bugs_dir / "articles_semantic_issues.json"
    if art_bugs_file.exists():
        for slug, a in json.loads(art_bugs_file.read_text(encoding="utf-8")).get("articles", {}).items():
            art_bugs_by_slug[slug] = a.get("issues", [])

    rec_bugs_by_route: dict[str, list[dict]] = {}
    rec_bugs_file = bugs_dir / "recommendation_cards_issues.json"
    if rec_bugs_file.exists():
        for it in json.loads(rec_bugs_file.read_text(encoding="utf-8")).get("issues", []):
            for rt in it.get("routes", []):
                rec_bugs_by_route.setdefault(rt, []).append(it)

    art_patched = 0
    rec_patched = 0
    art_skipped_array = 0
    art_missing: list[dict] = []
    art_count = 0
    reason_counts = Counter()

    for src in sorted(ARTICLES_BY_SLUG_DIR.glob("*.json")):
        slug = src.stem
        raw = json.loads(src.read_text(encoding="utf-8"))
        route = raw.get("route", "")
        category, province = _parse_article_meta(slug, route)
        raw_locs = raw.get("locales", {})
        clean_locs = {loc: _clean_locale_payload(v) for loc, v in raw_locs.items() if isinstance(v, dict)}

        for it in art_bugs_by_slug.get(slug, []):
            if it.get("error_type") == "array_mismatch":
                art_skipped_array += 1
                continue
            loc = it.get("locale", "")
            if loc in clean_locs and _apply_text_issue(
                clean_locs[loc], it.get("field", ""), it.get("target_text", ""), it.get("suggestion", "")
            ):
                art_patched += 1

        for it in rec_bugs_by_route.get(route, []):
            loc = it.get("locale", "")
            if loc in clean_locs and _apply_text_issue(
                clean_locs[loc], "blocks", it.get("target_text", ""), it.get("suggestion", "")
            ):
                rec_patched += 1

        for loc, loc_obj in clean_locs.items():
            _strip_recommendation_tail(loc_obj, loc, tail_markers)

        vi_obj = clean_locs.get(SOURCE_LOCALE, {})
        miss_locs = []
        for loc in TARGET_LOCALES:
            raw_status = raw_locs.get(loc, {}).get("status") if isinstance(raw_locs.get(loc), dict) else None
            reason = _is_untranslated(vi_obj, clean_locs.get(loc), raw_status)
            if reason:
                miss_locs.append({"locale": loc, "reason": reason})
                reason_counts[reason] += 1
        if miss_locs:
            art_missing.append({"slug": slug, "route": route, "missing": miss_locs})

        out_obj = {
            "slug": slug,
            "route": route,
            "category": category,
            "province": province,
            "locales": clean_locs,
        }
        (out_dir / "articles" / f"{slug}.json").write_text(
            json.dumps(out_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        art_count += 1

    # 4. Copy supplementary reference reports requested in clean-data/
    extra_copied = []
    rec_src = bugs_dir / "recommendation_cards_issues.json"
    if rec_src.exists():
        rec_data = json.loads(rec_src.read_text(encoding="utf-8"))
        for it in rec_data.get("issues", []):
            it.pop("routes", None)
            it.pop("repeat_count", None)
        (out_dir / "recommendation_cards_issues.json").write_text(
            json.dumps(rec_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        extra_copied.append("recommendation_cards_issues.json")

    hc_src = bugs_dir / "articles_hard_check.json"
    if hc_src.exists():
        hc_data = json.loads(hc_src.read_text(encoding="utf-8"))
        for drop_k in ("redirect_missing", "untranslated_body", "missing_metadata_only"):
            hc_data.pop(drop_k, None)
        if isinstance(hc_data.get("summary"), dict):
            hc_data["summary"] = {
                "note": "Removed redirect_missing, untranslated_body, missing_metadata_only (covered in missing_translations.json).",
                "partial_untranslated": len(hc_data.get("partial_untranslated", [])),
            }
        (out_dir / "articles_hard_check.json").write_text(
            json.dumps(hc_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        extra_copied.append("articles_hard_check.json")

    # 5. Write missing_translations.json, clean_missing_batches.json, and manifest.json
    missing_report = {
        "summary": {
            "i18n_locales_with_missing_keys": len(i18n_missing),
            "functional_pages_with_missing": len(func_missing),
            "articles_with_missing": len(art_missing),
            "article_missing_pairs": sum(len(x["missing"]) for x in art_missing),
            "article_missing_reasons": dict(reason_counts),
        },
        "i18n_missing": i18n_missing,
        "functional_missing": func_missing,
        "articles_missing": art_missing,
    }
    (out_dir / "missing_translations.json").write_text(
        json.dumps(missing_report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    batch_items = [
        {"file": f"{x['slug']}.json", "locales": [m["locale"] for m in x["missing"]]}
        for x in art_missing
    ]
    batches = [batch_items[i : i + BATCH_SIZE] for i in range(0, len(batch_items), BATCH_SIZE)]
    MISSING_BATCHES_FILE.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    db_ready = not i18n_missing and not func_missing and not art_missing
    manifest = {
        "source_bugs_dir": str(bugs_dir),
        "locales_count": len(ALL_LOCALES),
        "locales": ALL_LOCALES,
        "entities": {
            "i18n": {"files": len(ALL_LOCALES), "vi_keys": len(vi_flat), "patched_issues": i18n_patched},
            "functional": {"files": func_count, "patched_issues": func_patched},
            "articles": {
                "files": art_count,
                "patched_issues": art_patched,
                "skipped_array_mismatch": art_skipped_array,
            },
        },
        "missing": missing_report["summary"],
        "supplementary_files": extra_copied,
        "db_ready": db_ready,
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Built clean-data/: i18n={len(ALL_LOCALES)} (patched {i18n_patched}), "
        f"functional={func_count} (patched {func_patched}), "
        f"articles={art_count} (patched {art_patched}, skipped_array={art_skipped_array})"
    )
    print(
        f"Missing translations: i18n={len(i18n_missing)} locales, "
        f"functional={len(func_missing)} pages, "
        f"articles={len(art_missing)} articles ({missing_report['summary']['article_missing_pairs']} pairs, "
        f"{len(batches)} batches -> {MISSING_BATCHES_FILE.name})"
    )
    print(f"db_ready={db_ready}")


if __name__ == "__main__":
    main()
