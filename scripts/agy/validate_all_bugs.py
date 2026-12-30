#!/usr/bin/env python3
"""Validate all translation-issue JSON files in all-bugs/ against the unified schema."""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from config import BUGS_DIR

CORE_FIELDS = ("locale", "field", "vi_text", "target_text", "severity", "error_type", "reason", "suggestion")
VI_INSTR_RE = re.compile(
    r"\b(dịch|sửa|đổi|chuyển|kiểm tra|bỏ|thêm|thay|nên|cần|hoặc|ví dụ|vd:|đồng bộ|phiên âm|chuẩn hóa|xem lại|lưu ý|giữ nguyên|loại bỏ|bổ sung|cập nhật|chỉnh|viết lại|dùng|tạo|viết|không|chỉ|phải)\b"
    r"|→|\(.*?(tức|nghĩa là|nên|hoặc|thay vì|chứ không|phiên âm|dịch).*?\)",
    re.I,
)
HANZI_RE = re.compile(r"[\u4e00-\u9fff]")


def validate_file(path: Path) -> bool:
    d = json.loads(path.read_text(encoding="utf-8"))
    items = [it for a in d["articles"].values() for it in a["issues"]] if "articles" in d else d["issues"]

    req_fields = tuple(f for f in CORE_FIELDS if not (path.name == "recommendation_cards_issues.json" and f == "field"))
    total_sum = d.get("summary", {}).get("total_issues")
    missing_fields = sum(1 for x in items if any(f not in x for f in req_fields))
    multi = sum(1 for x in items if "locales" in x or "," in str(x.get("locale", "")))
    empty = sum(1 for x in items if not (x.get("suggestion") or "").strip())
    noop = sum(1 for x in items if (x.get("suggestion") or "").strip() == (x.get("target_text") or "").strip())
    trunc = sum(
        1
        for x in items
        if (x.get("suggestion") or "").strip().endswith("...")
        and not (x.get("vi_text") or "").strip().endswith("...")
    )
    ko_hanzi = sum(
        1
        for x in items
        if x.get("locale") == "ko"
        and HANZI_RE.search(re.sub(r"\([^)]*\)", "", x.get("suggestion") or ""))
    )

    ok = (total_sum == len(items)) and missing_fields == 0 and multi == 0 and empty == 0 and noop == 0 and trunc == 0 and ko_hanzi == 0
    status = "PASS" if ok else "FAIL"
    print(
        f"[{status}] {path.name}: count={len(items)}, summary.total_issues={total_sum}, "
        f"missing_fields={missing_fields}, multi={multi}, empty={empty}, noop={noop}, trunc={trunc}, ko_hanzi={ko_hanzi}"
    )
    return ok


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate all-bugs/*.json against unified schema.")
    parser.add_argument("--dir", type=Path, default=BUGS_DIR, help="Path to all-bugs directory to validate")
    args = parser.parse_args()

    targets = [
        "i18n_issues.json",
        "functional_issues.json",
        "articles_semantic_issues.json",
        "recommendation_cards_issues.json",
    ]
    found = [args.dir / fn for fn in targets if (args.dir / fn).exists()]
    if not found:
        print(f"No target JSON files found in {args.dir}")
        sys.exit(1)
    all_ok = all(validate_file(p) for p in found)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
