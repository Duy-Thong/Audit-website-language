# Playbook: Quy Trình Cào, Extract, Dịch Sạch & Import Đa Ngôn Ngữ

Tài liệu này hướng dẫn **cách dựng và vận hành toàn bộ quy trình làm dữ liệu đa ngôn ngữ cho website** theo luồng gọn nhẹ:
**Trinh sát web → Cào & Extract (`data/`) → Đóng gói `clean-data/` → Giao LLM (Gemini) dịch thẳng từ nguồn `vi` ra `.xlsx` → Import & Validate tự động**.

> Không làm bước "đọc bản dịch cũ để bắt lỗi" — dịch thẳng từ nguồn `vi` giúp tiết kiệm token, tránh sót lỗi cũ và đảm bảo văn phong nhất quán trên cả 15 ngôn ngữ mục tiêu.

---

## Giai đoạn 1: Trinh sát website (Reconnaissance)

**Mục tiêu:** Hiểu kiến trúc render của website (Next.js App Router, RSC payload, API, hay HTML tĩnh), cách lưu từ điển i18n, danh sách URL và cấu trúc DOM trước khi viết script cào.

### Prompt mẫu (giao cho AI)
```text
Tôi muốn cào và dịch đa ngôn ngữ cho website <URL_WEBSITE> (ngôn ngữ nguồn: vi; mục tiêu: en, ja, ko, zh, ...).
Hãy trinh sát kỹ thuật trang web bằng curl / Python (không mở trình duyệt) và báo cáo:
1. Website dùng framework gì? Từ điển i18n nằm ở JSON public, API, hay nhúng trong HTML/RSC (`self.__next_f.push`)?
2. Danh sách tất cả routes lấy từ đâu (`sitemap.xml`, menu, link nội bộ)?
3. Cấu trúc DOM của 1 trang chức năng và 1 bài viết chi tiết: nội dung chính nằm ở thẻ nào (`<main>`, `<article>`)? Có thành phần lặp lại ở cuối trang ("ĐỊA ĐIỂM GẦN ĐÂY", "BÀI VIẾT LIÊN QUAN"...) cần tách riêng không?
Đề xuất cấu trúc lưu trữ `data/` và bộ script cào.
```

---

## Giai đoạn 2: Viết bộ script Cào & Extract (`scripts/crawl/`)

Tách rời bước **tải web** và bước **bóc tách JSON** để có thể tái bóc tách nhiều lần mà không phải tải lại HTML:

```text
data/
├── i18n/<locale>.json                  # Từ điển UI theo ngôn ngữ
├── routes.json                         # Danh sách toàn bộ route duy nhất
├── download_manifest.json              # Log HTTP status của từng URL đã tải
├── chunks/*.js                         # JS bundle client-side
├── pages/<locale>/**/*.html            # HTML gốc (cache để tái bóc tách)
├── functional/by-slug/<slug>.json      # Các trang chức năng
└── articles/by-slug/<slug>.json        # Từng bài viết (`route` + `locales: {vi, ...}`)
```

Bộ script chuẩn trong `scripts/crawl/`:
1. `00_detect_locales.py`: Tự phát hiện ngôn ngữ mới từ JS chunks + kiểm tra HTTP 200, tự cập nhật `scripts/config.py`.
2. `01_extract_i18n.py`: Trích từ điển i18n ra `data/i18n/<locale>.json`.
3. `02_discover_routes_and_chunks.py`: Quét `sitemap.xml` + link nội bộ ra `data/routes.json`, tải JS chunks.
4. `03_download_all_pages.py`: Tải toàn bộ routes × locales về `data/pages/` (hỗ trợ resume, `--force`, follow redirect).
5. `04_scan_js_hardcoded.py`: Quét chuỗi tiếng Việt hardcode trong JS chunks.
6. `05_extract_articles_and_functional.py`: Bóc tách `title`, `description`, `h1`, `headings`, `blocks` từ `<main>` ra `data/functional/by-slug/` và `data/articles/by-slug/`.

Chạy gộp tất cả bằng 1 lệnh:
```bash
python scripts/run_crawl_and_prepare.py
```

---

## Giai đoạn 3: Chuẩn bị `clean-data/` & Chia Batch (`scripts/agy/`)

1. Chạy `python scripts/agy/build_clean_data.py` để tạo/cập nhật cây thư mục `clean-data/` (`articles/`, `functional/`, `i18n/`) tách sạch phần đề xuất cuối trang và đồng bộ theo `locales.vi`.
2. Chia các bài/ngôn ngữ còn thiếu vào `scripts/agy/clean_check_batches.json` (mỗi batch ~20 bài).

---

## Giai đoạn 4: Giao Gemini dịch thẳng từ `locales.vi` ra Excel (`.xlsx`)

**Nguyên tắc cốt lõi:**
- **Chỉ đọc `locales.vi`** (`title`, `description`, `h1`, `headings`, `blocks`), không đọc bản dịch cũ.
- **100% LLM tự dịch trực tiếp** theo ngữ cảnh văn hóa Việt Nam — **tuyệt đối không** dùng script Python, regex hay API dịch để sinh văn bản. Python chỉ dùng ở bước cuối để ghi các chuỗi đã dịch ra `.xlsx`.
- **Chạy 2 batch/lần** (~40 bài / 600 cặp) để tránh hụt context; có thể mở nhiều tab/tài khoản Gemini chạy song song các batch không trùng nhau.
- **Chuẩn file Excel đầu ra:**
  - Sheet 1 `Clean_Translations`: `Batch | Slug | Route | Locale | Field | VI Text | Clean Translation` (trong đó `Field` dùng đúng `title`, `description`, `h1`, `headings[0..M-1]`, `blocks[0..N-1]`).
  - Sheet 2 `Review_Coverage`: `Batch | Slug | Route | Translated Locales | Status`.
- Xem prompt đầy đủ tại [`scripts/agy/HANDOFF_CLEAN_CHECK.md`](../scripts/agy/HANDOFF_CLEAN_CHECK.md).

---

## Giai đoạn 5: Import, Kiểm tra chất lượng & Validate

Sau khi tải file `.xlsx` từ Gemini về `temp/`:

1. **Chạy thử (dry-run):**
   ```bash
   python scripts/agy/import_clean_translations.py temp/<file>.xlsx --dry-run
   ```
2. **Import vào `clean-data/articles/` và cập nhật `review_state.json`:**
   ```bash
   python scripts/agy/import_clean_translations.py temp/<file>.xlsx
   ```
3. **Kiểm tra chất lượng & cấu trúc:**
   - Rà soát `ko` thuần Hangul (không Hanzi), không sót dấu tiếng Việt ở các ngôn ngữ khác, giữ `...` nếu `vi.description` kết thúc bằng `...`, không lỗi `**`, không ô trống.
   - Đảm bảo `headings` và `blocks` của mọi locale khớp đúng độ dài với `vi` (nếu `vi.headings == []` mà còn sót `headings` cũ thì dọn về `[]`).
4. **Validate toàn bộ `clean-data/`:**
   ```bash
   python scripts/agy/validate_clean_data.py
   ```
5. **Commit** `clean-data/`, `scripts/agy/review_state.json` và `temp/*.xlsx` lên Git.

---

## Giai đoạn 6: Bảo trì khi web có bài mới hoặc ngôn ngữ mới

Khi web cập nhật nội dung hoặc thêm ngôn ngữ mới, **không cần dịch lại phần đã xong**:
1. Chạy `python scripts/run_crawl_and_prepare.py` (tự nhận diện ngôn ngữ mới, tải HTML mới và bóc tách JSON).
2. Chạy `python scripts/agy/build_clean_data.py` để giữ nguyên phần đã hoàn tất và lọc ra danh sách bài/ngôn ngữ còn thiếu.
3. Giao Gemini dịch đúng phần thiếu theo Giai đoạn 4 → Import & Validate theo Giai đoạn 5.
