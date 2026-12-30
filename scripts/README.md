# Hướng dẫn Quy Trình Audit Đa Ngôn Ngữ Bằng AGY (`scripts/`)

Tài liệu này hướng dẫn từng bước để người sau có thể **cào lại dữ liệu mới nhất** từ `https://v3-deepculture.vercel.app/` và chạy lại **toàn bộ quy trình audit bằng AGY** (Antigravity + subagents).

> **Yêu cầu môi trường**: Python 3.10+ (thư viện chuẩn + `urllib3`). Luôn chạy lệnh từ thư mục gốc của repo. Toàn bộ cấu hình ngôn ngữ (`ALL_LOCALES`, `TARGET_LOCALES`, `OUT_DIR`) nằm tập trung tại [`scripts/config.py`](./config.py).

---

## Tổng quan quy trình 3 bước

```text
[1] scripts/crawl/ (01 → 05)  ──▶  [2] AGY Audit (Phase 1, 2, 3a, 3b)  ──▶  [3] scripts/agy/ (Render & All-Bugs JSON)
```

---

## Bước 1: Crawl, trích xuất & tự động chia batch (`scripts/run_crawl_and_prepare.py`)

Chạy **1 lệnh duy nhất** từ thư mục gốc để cào dữ liệu mới, bóc tách JSON, cập nhật `crawl_and_review_status.json` và tạo sẵn `scripts/agy/batches.json` (chỉ gồm các bài/ngôn ngữ mới đã dịch):

```bash
python scripts/run_crawl_and_prepare.py
```

*(Hoặc chạy lẻ từng script trong `scripts/crawl/` nếu chỉ cần cập nhật một phần:)*

```bash
python3 scripts/crawl/01_extract_i18n.py
python3 scripts/crawl/02_discover_routes_and_chunks.py
python3 scripts/crawl/03_download_all_pages.py
python3 scripts/crawl/04_scan_js_hardcoded.py
python3 scripts/crawl/05_extract_articles_and_functional.py
```

| Thứ tự | Script | Mục đích | Đầu ra chính |
|---|---|---|---|
| 0 | `00_detect_locales.py` | Tự quét JS chunk + kiểm tra HTTP 200, tự thêm ngôn ngữ mới vào `scripts/config.py` (không cần sửa code tay). | `scripts/config.py` (cập nhật nếu có ngôn ngữ mới) |
| 1 | `01_extract_i18n.py` | Tải trang gốc các locale, parse luồng RSC lấy từ điển `LanguageProvider`. | `data/i18n/<locale>.json` (`723` keys/file) |
| 2 | `02_discover_routes_and_chunks.py` | Đọc `sitemap.xml`, crawl liên kết nội bộ và tải các file JS chunk tĩnh. | `data/routes.json`, `data/chunks/*.js` |
| 3 | `03_download_all_pages.py` | Tải toàn bộ routes × 8 locales bằng `urllib3` (có follow redirect & resume). | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `04_scan_js_hardcoded.py` | Quét chuỗi tiếng Việt hardcode trong JS chunks (decode `\xNN`/`\uNNNN`). | `data/hardcoded/js_hardcoded.json`, `data/hardcoded_js_strings.json` |
| 5 | `05_extract_articles_and_functional.py` | Bóc tách sạch `url`, `title`, `description`, `h1`, `headings`, `blocks` từ `<main>`. | `data/articles/by-slug/*.json`, `data/functional/by-slug/*.json` |

---

## Bước 2: Chạy AGY Audit (4 giai đoạn)

Tạo thư mục báo cáo mới `audit-reports/agy_YYYYMMDD_HHMMSS/` (hoặc cập nhật thư mục hiện tại) và chạy AGY rà soát theo thứ tự:

### Giai đoạn 1 — Audit từ điển i18n (`data/i18n/*.json`)
- Chia 723 keys thành 7 nhóm theo namespace (`common`, `home`, `restore`, `vanHoa`, `chatbot`, `heritage`, `keChuyen`).
- Đối chiếu `vi` với 7 ngôn ngữ (`en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`), xuất ra `i18n/<group>.md` đủ **8 cột**:
  `Locale | Mức độ | Key | Nguồn / Vị trí sửa | Tiếng Việt (vi) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa`.

### Giai đoạn 2 — Audit 9 trang chức năng (`data/functional/by-slug/*.json`)
- Kiểm tra từng trang (`home`, `chat`, `cong-dong`, `cong-dong__khoanh-khac`, `dong-chay-thoi-gian`, `hoc-tieng-viet`, `ke-chuyen`, `tet-viet-2027`, `van-hoa`), xuất ra `functional/<slug>.md`.
- Lưu ý kiểm tra kỹ trộn chữ Việt có dấu trong tên địa danh ở `ja`/`ko`/`zh`.

### Giai đoạn 3a — Quét lọc cứng toàn bộ bài viết (`articles_hard_check.md`)
- Dùng script/kiểm tra cơ học để phân loại 4 nhóm lỗi nặng:
  1. Trang ngoại ngữ bị redirect / `0` blocks (`CRITICAL`)
  2. Bài chưa dịch nội dung thân bài (`>= 5` đoạn còn tiếng Việt, `CRITICAL`)
  3. Đã dịch thân bài nhưng sót `h1` / `title` / `description` (`CRITICAL`)
  4. Sót `1–4` đoạn nội dung tiếng Việt (`HIGH`)

### Giai đoạn 3b — Review ngữ nghĩa bài viết bằng subagent AGY song song
1. Chia bài viết có bản dịch thành các batch 20 bài:
   ```bash
   python3 scripts/agy/make_batches.py
   ```
2. Chạy song song từng wave ~8–10 subagent (`research`), mỗi subagent xử lý 1 batch index trong `scripts/agy/batches.json`.
   > **Lưu ý quan trọng:** Yêu cầu mỗi subagent **ghi kết quả JSON trực tiếp ra file** `results/batch_N.json` (không chỉ trả lời qua tin nhắn), rồi gộp lại thành `scripts/agy/wave_results.json` và commit sau mỗi wave.

#### Prompt chuẩn cho subagent AGY (Phase 3b)
```text
Bạn review chất lượng dịch cho website Deep Culture (văn hóa Việt Nam).
Đọc batch số N (index N-1) trong scripts/agy/batches.json (list 20 file).
Với mỗi file trong data/articles/by-slug/, so sánh bản tiếng Việt (vi) với 7 bản dịch en, ja, ko, zh, fr, de, es.

QUY TẮC BẮT BUỘC (tránh false positive và trùng lặp):
1. BỎ QUA phần thẻ đề xuất cuối trang: dừng kiểm tra blocks/headings từ mốc "ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN" trở về cuối (hoặc tách riêng).
2. BỎ QUA field `description` nếu bản `vi` bị cắt cụt kết thúc bằng `...` hoặc `…`.
3. BỎ QUA nội dung hoàn toàn chưa dịch (đã có ở Phase 3a), tên riêng tiếng Việt giữ nguyên hợp lệ, quy ước UX ("(VI)", "100 %"), và số hiệu quyết định hành chính (vd "2499/QĐ-TTg").
4. TẬP TRUNG BẮT LỖI THẬT:
   - Sai tên địa danh/nhân vật, sai thuật ngữ văn hóa, sai mốc lịch sử/số liệu.
   - Dịch sai nghĩa, thiếu/thừa ý, lệch mảng (index shift).
   - Sai ngữ pháp rõ (vd giống của "pagode" tiếng Pháp).
   - Trộn chữ Việt có dấu ngoài ngoặc trong thân bài `ja`/`ko`/`zh`, hoặc sót chữ Hán ngoài ngoặc trong `ko`, hoặc lẫn cụm tiếng Anh/không dấu.
5. Kiểm tra ĐÚNG chỉ số `blocks[i]` / `headings[i]` trong JSON gốc.

Mỗi lỗi gồm: locale, field, vi_text, target_text (<=120 ký tự), severity (HIGH/MEDIUM/LOW), error_type, reason, suggestion (chỉ ghi text chuẩn đề xuất thay thế).
Ghi kết quả vào file `results/batch_N.json` dạng `{"batch": N, "articles": {"<slug>": [issues]}}` (bài không lỗi để mảng rỗng).
```

---

## Bước 3: Hậu xử lý, khử trùng & xuất `all-bugs/*.json` (`scripts/agy/`)

Sau khi có `scripts/agy/wave_results.json`, chạy lần lượt để sinh báo cáo Markdown chi tiết và bộ JSON tổng hợp cho Dev:

| Script | Tác dụng |
|---|---|
| `sync_status.py` | Kiểm tra nhanh trang nào đã tải HTML (`data/pages/`), bài nào đã review (`review_state.json`), phần nào mới/chưa review. |
| `make_batches.py --only-new` | Chia batch riêng các bài/ngôn ngữ mới chưa có trong `review_state.json` (bỏ `--only-new` để chia toàn bộ). |
| `mark_reviewed.py` | Cập nhật `review_state.json` sau khi review xong (`--from-batches`, `--i18n-locales`, `--func-page`). |
| `render_articles.py` | Render `articles/<slug>.md`, `articles_semantic_index.md` và cập nhật `INDEX.md`. |
| `dedup_recommendations.py` | Tách lỗi thẻ đề xuất cuối trang ra khỏi từng bài và gộp trùng theo `(locale, vi_text, target_text)`. |
| `export_consolidated_json.py` | Xuất bộ `all-bugs/*.json` cho lần chạy hiện tại (`audit-reports/agy_<run_id>/all-bugs/`) theo chuẩn thống nhất (`summary.total_issues`, `1` item = `1` `locale` đơn, 8 trường lõi). |
| `merge_all_bugs.py` | Gộp toàn bộ các đợt `audit-reports/agy_*/all-bugs/` thành bản tổng hợp duy nhất tại `audit-reports/all-bugs/` (hỗ trợ `--dry-run`). |
| `validate_all_bugs.py` | Kiểm tra schema & chất lượng `suggestion` trên `all-bugs/*.json` (hỗ trợ `--dir <path>`, mặc định kiểm tra `OUT_DIR/all-bugs`). |
| `import_excel_results.py` | Import file `.xlsx` Phase 3b từ Gemini Web (`Articles_Semantic_Issues` + `Review_Coverage`) vào `all-bugs/articles_semantic_issues.json` và `review_state.json`. |
| `verify_fixes.py` | Flow kiểm chứng sau khi Dev fix: đối chiếu `audit-reports/all-bugs/` với `data/` mới tải lại (`--force`), báo rõ `fixed` vs `still_open`. |

> **Lưu ý khi xuất `hardcoded_js_issues.json`:** luôn decode `\xNN`/`\uNNNN` để lọc bỏ cấu hình `viLabel`, nhãn chọn ngôn ngữ song ngữ (`English (Tiếng Anh)`...), bảng từ điển nội bộ `{vi, en, ...}` và chuỗi so sánh logic (`===`) trước khi bàn giao cho Dev.
