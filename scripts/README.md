# Hướng Dẫn Kỹ Thuật Bộ Script (`scripts/`)

Tài liệu mô tả chi tiết các script cào dữ liệu (`scripts/crawl/`) và xử lý/import/validate `clean-data/` (`scripts/agy/`).

> **Yêu cầu môi trường:** Python 3.10+ (`pip install -r docs/requirements.txt`). Luôn chạy lệnh từ thư mục gốc repo. Toàn bộ cấu hình ngôn ngữ (`ALL_LOCALES`, `TARGET_LOCALES`, `BASE_SITE_URL`) nằm tập trung tại [`scripts/config.py`](./config.py).

---

## Tổng quan luồng chạy

```text
[1] scripts/crawl/ (00 → 05)  ──▶  [2] build_clean_data.py  ──▶  [3] Gemini dịch (.xlsx)  ──▶  [4] import & validate clean-data/
```

---

## Bước 1: Cào & Extract (`scripts/crawl/` và `scripts/run_crawl_and_prepare.py`)

Chạy **1 lệnh duy nhất** từ thư mục gốc để tự nhận diện ngôn ngữ mới, cào HTML, bóc tách JSON ra `data/` và cập nhật `data/crawl_and_review_status.json`:

```bash
python scripts/run_crawl_and_prepare.py
```

*(Hoặc chạy lẻ từng script khi cần cập nhật từng phần:)*

| Thứ tự | Script | Mục đích | Đầu ra chính |
|---|---|---|---|
| 0 | `00_detect_locales.py` | Quét JS chunk + kiểm tra HTTP 200, tự thêm ngôn ngữ mới vào `scripts/config.py`. | `scripts/config.py` |
| 1 | `01_extract_i18n.py` | Tải trang gốc các locale, parse luồng RSC lấy từ điển `LanguageProvider`. | `data/i18n/<locale>.json` |
| 2 | `02_discover_routes_and_chunks.py` | Đọc `sitemap.xml`, crawl liên kết nội bộ và tải các file JS chunk tĩnh. | `data/routes.json`, `data/chunks/*.js` |
| 3 | `03_download_all_pages.py` | Tải toàn bộ routes × locales (hỗ trợ resume, `--force`, `--routes`, follow redirect). | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `04_scan_js_hardcoded.py` | Quét chuỗi tiếng Việt hardcode trong JS chunks. | `data/hardcoded/js_hardcoded.json` |
| 5 | `05_extract_articles_and_functional.py` | Bóc tách `url`, `title`, `description`, `h1`, `headings`, `blocks` từ `<main>`. | `data/articles/by-slug/*.json`, `data/functional/by-slug/*.json` |

---

## Bước 2: Đóng gói `clean-data/` & Giao Gemini dịch

1. Chạy `python scripts/agy/build_clean_data.py` để tạo/cập nhật `clean-data/` (`articles/`, `functional/`, `i18n/`).
2. Giao Gemini dịch thẳng từ `locales.vi` theo danh sách batch trong `scripts/agy/clean_check_batches.json` và hướng dẫn tại [`scripts/agy/HANDOFF_CLEAN_CHECK.md`](./agy/HANDOFF_CLEAN_CHECK.md).

---

## Bước 3: Import & Validate (`scripts/agy/`)

| Script | Tác dụng |
|---|---|
| `build_clean_data.py` | Tạo/đồng bộ cấu trúc `clean-data/` từ `data/`. |
| `import_clean_translations.py` | Import file `.xlsx` (`Clean_Translations` + `Review_Coverage`) từ Gemini thẳng vào `clean-data/articles/` và cập nhật `review_state.json` (hỗ trợ `--dry-run`). |
| `validate_clean_data.py` | Kiểm tra toàn bộ `clean-data/`: thiếu key i18n, thiếu cặp bài–locale, block rỗng, chuỗi còn giống `vi`, lỗi schema. |
| `sync_status.py` | Kiểm tra nhanh trang nào đã tải HTML (`data/pages/`), bài nào đã hoàn tất (`review_state.json`). |
| `mark_reviewed.py` | Đánh dấu thủ công các bài/ngôn ngữ đã hoàn tất vào `scripts/agy/review_state.json`. |
| `verify_fixes.py` | Đối chiếu dữ liệu mới cào lại từ web sau khi Dev cập nhật. |

*(Các script còn lại như `make_batches.py`, `render_articles.py`, `dedup_recommendations.py`, `export_consolidated_json.py`, `merge_all_bugs.py`, `validate_all_bugs.py`, `import_excel_results.py`, `apply_qa_v3.py` là công cụ của luồng audit cũ trước đây.)*
