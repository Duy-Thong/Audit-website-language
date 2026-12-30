# Playbook: Quy Trình Tạo & Vận Hành Repo Audit Đa Ngôn Ngữ Bằng AI

Tài liệu này hướng dẫn **cách xây dựng lại toàn bộ repo audit tương tự từ con số 0** cho một website đa ngôn ngữ bất kỳ: từ lúc **cho AI trinh sát website → viết script cào & lưu trữ data → chạy AI review theo từng giai đoạn → dùng AI/Gemini phản biện chéo → đóng gói `all-bugs/*.json` cho Dev**.

---

## Giai đoạn 1: Prompt cho AI đi trinh sát website (Reconnaissance)

**Mục tiêu:** Hiểu kiến trúc render của website (Next.js App Router, RSC payload, API, hay HTML tĩnh), cách lưu từ điển i18n, cấu trúc URL, và phát hiện sớm các thành phần lặp lại (như header, footer, thẻ đề xuất cuối bài) trước khi cào hàng loạt.

### Prompt mẫu (giao cho AI)
```text
Tôi muốn audit đa ngôn ngữ website <URL_WEBSITE> (gồm các ngôn ngữ: vi, en, ja, ko, zh, fr, de, es).
Hãy trinh sát kỹ thuật trang web bằng curl / Python (không mở trình duyệt) và báo cáo cho tôi:
1. Website dùng framework gì? Từ điển i18n nằm ở file JSON public, API, hay nhúng trong HTML/RSC (`self.__next_f.push`)?
2. Danh sách tất cả routes nằm ở đâu (`sitemap.xml`, menu điều hướng, hay link nội bộ)? Có route nào bị redirect (301/307/308) theo ngôn ngữ không?
3. Cấu trúc DOM của 1 trang chức năng (vd `/`) và 1 bài viết chi tiết: nội dung chính nằm trong thẻ nào (`<main>`, `<article>`)? Cuối trang có cụm thẻ đề xuất lặp lại ("ĐỊA ĐIỂM GẦN ĐÂY", "BÀI VIẾT LIÊN QUAN"...) lẫn vào thân bài không?
4. Các file JS bundle (`/_next/static/chunks/*.js`) có chứa chuỗi tiếng Việt hardcode không? Encoding thế nào (`UTF-8`, `\xNN`, `\uNNNN`)?
Đừng viết code cào vội, hãy tóm tắt kiến trúc và đề xuất cấu trúc thư mục lưu trữ `data/`.
```

---

## Giai đoạn 2: Prompt viết script cào & thiết kế lưu trữ (`data/`)

**Mục tiêu:** Tách rời hoàn toàn bước **cào dữ liệu** và bước **AI review**. Dữ liệu sau khi cào phải sạch, có cấu trúc theo `slug` và `locale` để AI đọc trực tiếp từng file JSON mà không phải fetch lại web.

### Thiết kế lưu trữ chuẩn (`data/`)
```text
data/
├── i18n/<locale>.json                  # Từ điển UI trích từ LanguageProvider (1 file / ngôn ngữ)
├── routes.json                         # Danh sách toàn bộ route duy nhất
├── download_manifest.json              # Log HTTP status của từng URL đã tải
├── chunks/*.js                         # Các file JS bundle client-side
├── hardcoded/js_hardcoded.json         # Chuỗi tiếng Việt hardcode quét từ JS chunks
├── pages/<locale>/**/*.html            # HTML gốc (cache để tái bóc tách không cần tải lại)
├── functional/by-slug/<slug>.json      # Các trang chức năng (mỗi file chứa đủ 8 locale)
└── articles/by-slug/<slug>.json        # Từng bài viết (mỗi file chứa `route` + `locales: {vi, en, ...}`)
```

### Prompt mẫu viết bộ script cào
```text
Dựa trên kết quả trinh sát, hãy viết bộ script Python trong `scripts/crawl/` (đánh số `01_`..`05_`, chỉ dùng stdlib + `urllib3`):
1. `01_extract_i18n.py`: Tải trang chủ 8 locale, parse RSC payload lấy toàn bộ JSON từ điển i18n ra `data/i18n/<locale>.json`.
2. `02_discover_routes_and_chunks.py`: Đọc `sitemap.xml` + link nội bộ để xuất `data/routes.json`, tải các JS chunks về `data/chunks/`.
3. `03_download_all_pages.py`: Tải toàn bộ routes × 8 locales về `data/pages/` bằng connection pooling, hỗ trợ resume nếu file đã có, follow redirect và ghi nhận URL redirect vào `data/download_manifest.json`.
4. `04_scan_js_hardcoded.py`: Decode `\xNN` và `\uNNNN` trong `data/chunks/*.js`, trích chuỗi tiếng Việt không nằm trong `data/i18n/vi.json`, lọc bỏ nhãn config (`viLabel`, bảng `{vi, en, ...}`, biểu thức so sánh `===`), gắn `route_hints`.
5. `05_extract_articles_and_functional.py`: Bóc tách `title`, `description`, `h1`, `headings`, `blocks` từ `<main>` của HTML ra `data/functional/by-slug/` và `data/articles/by-slug/`.
Lưu ý: Đánh dấu rõ hoặc tách riêng phần thẻ đề xuất cuối trang ("ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN") để bước review bài viết không chấm lặp hàng nghìn lần.
```

---

## Giai đoạn 3: Prompt chạy Review (AGY + Subagents)

**Bài học thực tế:**
- Không dùng các model quá nhỏ (như Flash Lite) để tự chấm hàng loạt vì sinh ra rất nhiều false positive và bỏ sót lỗi ngữ nghĩa sâu.
- Để **1 agent chấm `vi` + cả 7 ngôn ngữ cùng lúc** trên một đơn vị (1 nhóm i18n / 1 trang chức năng / 1 bài viết) giúp đối chiếu chéo nhất quán hơn hẳn việc tách 7 lần chạy lẻ.
- Chia làm **4 phase** từ dễ đến khó để không tốn token vào bài chưa dịch:

### Phase 1 — Review từ điển i18n (`data/i18n/*.json`)
```text
Đọc `data/i18n/*.json` (chia theo namespace: common, home, restore, vanHoa, chatbot, heritage, keChuyen).
Với mỗi key, đối chiếu bản `vi` với 7 ngôn ngữ `en, ja, ko, zh, fr, de, es`.
Bắt các lỗi thật: dịch sai nghĩa/sai khái niệm sản phẩm, trái ngược nghĩa, sai ngữ pháp, sót tiếng Việt, sai placeholder `{...}`.
Bỏ qua: tên thương hiệu giữ nguyên, quy ước UX như `(VI)`, `100 %`.
Xuất kết quả ra Markdown có cột `Nguồn / Vị trí sửa` trên UI để dev dễ tìm chỗ sửa.
```

### Phase 2 — Review trang chức năng (`data/functional/by-slug/*.json`)
```text
Review từng file trong `data/functional/by-slug/`. So sánh `vi` với 7 ngôn ngữ ở `title`, `description`, `h1`, `headings`, `blocks`.
Ghi rõ cột `Nguồn / Vị trí sửa` (thuộc i18n key nào, CMS hay component nào).
Nếu cùng một chuỗi bị chưa dịch giống nhau ở nhiều ngôn ngữ thì gộp chung các locale vào 1 dòng.
Kiểm tra kỹ lỗi trộn chữ Việt có dấu trong tên địa danh ở `ja`/`ko`/`zh`.
```

### Phase 3a — Quét lọc cứng toàn bộ bài viết (Script cơ học)
```text
Viết script Python quét toàn bộ `data/articles/by-slug/*.json` trên 7 ngôn ngữ để lọc ra các lỗi cứng (chưa cần AI đọc ngữ nghĩa):
1. Trang ngoại ngữ bị redirect / `0` blocks (CRITICAL).
2. Bài chưa dịch thân bài (`>= 5` đoạn còn nguyên tiếng Việt, CRITICAL).
3. Đã dịch thân bài nhưng sót `h1` / `title` / `description` tiếng Việt (CRITICAL).
4. Sót `1–4` đoạn tiếng Việt trong bài (HIGH).
Xuất ra `articles_hard_check.md` và `articles_hard_check.json`.
```

### Phase 3b — Review ngữ nghĩa bài viết bằng Subagent song song
1. Chạy `make_batches.py` để chia các bài có bản dịch thành các batch 20 bài (`batches.json`).
2. Chạy từng wave **8–10 subagent song song**, mỗi agent nhận 1 batch.
3. **Bắt buộc** subagent ghi kết quả JSON ra đĩa (`results/batch_N.json`), không chỉ trả lời qua tin nhắn (tránh mất dữ liệu khi nén hội thoại). Sau mỗi wave: gộp kết quả, render báo cáo và `commit + push` ngay.

```text
Bạn review chất lượng dịch cho website <TÊN_SITE>.
Đọc batch số N (index N-1) trong `batches.json` (20 bài).
Với mỗi bài trong `data/articles/by-slug/`, so sánh bản `vi` với 7 bản dịch `en, ja, ko, zh, fr, de, es`.

QUY TẮC BẮT BUỘC:
1. BỎ QUA phần thẻ đề xuất cuối trang (từ mốc "ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN" trở về cuối).
2. BỎ QUA field `description` nếu bản `vi` bị cắt cụt kết thúc bằng `...` hoặc `…`.
3. BỎ QUA nội dung hoàn toàn chưa dịch (đã có ở Phase 3a), tên riêng tiếng Việt hợp lệ, quy ước UX, và số hiệu văn bản hành chính (vd `2499/QĐ-TTg`).
4. TẬP TRUNG BẮT LỖI THẬT: sai tên địa danh/nhân vật, sai thuật ngữ văn hóa, sai mốc lịch sử/số liệu, dịch sai nghĩa, lệch mảng (`index shift`), sai giống ngữ pháp (vd `le pagode` → `la pagode` trong tiếng Pháp), trộn chữ Việt có dấu ngoài ngoặc trong `ja`/`ko`/`zh`, sót chữ Hán ngoài ngoặc trong `ko`.
5. Ghi ĐÚNG chỉ số `blocks[i]` / `headings[i]` khớp với JSON gốc.

Mỗi lỗi gồm: `locale, field, vi_text, target_text (<=120 ký tự), severity (HIGH/MEDIUM/LOW), error_type, reason, suggestion` (chỉ ghi text chuẩn thay thế trực tiếp).
Ghi kết quả ra file `results/batch_N.json` dạng `{"batch": N, "articles": {"<slug>": [issues]}}`.
```

---

## Giai đoạn 4: Prompt cho Gemini / AI khác phản biện chéo (Cross-Audit & QA)

**Mục tiêu:** Dùng một AI độc lập (Gemini hoặc phiên AGY mới) viết script đối chiếu thẳng **báo cáo của AGY** với **dữ liệu JSON gốc** để bắt 2 thứ:
1. **Điểm sai (False Positives / Lỗi hậu xử lý):** báo lỗi trên chuỗi bị cắt `...`, ghi sai chỉ số `blocks[i]`, rơi key khi export JSON, nhãn cấu hình nội bộ (`viLabel`, `nativeLabel`), khác dấu ở `en`/`es`, chú thích trong ngoặc `(...)` ở CJK/Hanja, lỗi kỹ thuật Unicode NFD.
2. **Điểm thiếu (Missed Bugs):** các lỗi cơ học còn sót trên hàng trăm bài (chữ Hán ngoài ngoặc trong `ko`, trộn dấu Việt ngoài ngoặc trong `ja`/`ko`/`zh`, lẫn cụm từ không dấu/tiếng Anh, thẻ đề xuất lệch chuẩn `H1` của bài đích).

### Prompt mẫu phản biện chéo
```text
Tôi đã chạy audit xong toàn bộ website trong thư mục `all-bugs/*.json`.
Hãy đóng vai QA độc lập: viết script đối chiếu trực tiếp toàn bộ báo cáo trong `all-bugs/*.json` với dữ liệu gốc trong `data/` (`i18n/`, `functional/by-slug/`, `articles/by-slug/`, `chunks/`), tuyệt đối không đoán mò.

Xuất cho tôi báo cáo gồm 2 phần kèm bằng chứng trích trực tiếp từ JSON gốc:
1. ĐIỂM SAI / NHIỄU TRONG BÁO CÁO HIỆN TẠI:
   - Các dòng `NOT_FOUND` hoặc `INDEX_MISMATCH` (ghi sai `blocks[i]`/`headings[i]`).
   - False positive do `vi` bị cắt `...`, do khác dấu tiếng Việt ở `en`/`es`, do chú thích hợp lệ trong ngoặc `(...)` ở CJK/Hanja, hoặc nhãn cấu hình trong JS chunks.
   - Các key bị rơi mất khi chuyển từ Markdown sang JSON, hoặc lỗi cấu trúc lẫn vào danh sách sửa text, hoặc `suggestion` bị NO-OP (`target == suggestion`) / còn dạng câu văn hướng dẫn.
2. ĐIỂM THIẾU CÒN SÓT TRONG DATA GỐC:
   - Lỗi trộn chữ Việt có dấu ngoài ngoặc trong `ja`/`ko`/`zh` (loại trừ số hiệu văn bản như `QĐ-...`).
   - Lỗi sót chữ Hán ngoài ngoặc trong `ko` (loại trừ chú thích Hanja hợp lệ trong ngoặc `(...)`).
   - Lỗi lẫn cụm tiếng Anh / tiếng Việt không dấu trong thân bài ngoại ngữ.
   - Lỗi thẻ đề xuất lệch chuẩn `H1` bài đích (đã gộp trùng).
   - Tách riêng lỗi kỹ thuật `nfd_unicode` để fix bằng code (`NFC` normalize), không trộn vào lỗi dịch.
```

> **Lưu ý khi nhận kết quả phản biện:** Luôn chạy kiểm chứng ngược lại một lượt trên dữ liệu gốc (như kiểm tra tỷ lệ trong ngoặc vs ngoài ngoặc, hay `QĐ-...`) để tránh trường hợp AI phản biện dùng regex quá rộng làm đội số lượng lỗi thiếu giả.

---

## Giai đoạn 5: Hậu xử lý & đóng gói `all-bugs/*.json` cho Dev

Sau khi xử lý xong các điểm sai/thiếu từ bước phản biện, gom toàn bộ đầu mục cần fix vào **1 thư mục duy nhất** (`audit-reports/<run_id>/all-bugs/`) để Dev không phải mở hàng trăm file chi tiết:

1. `hardcoded_js_issues.json`: gộp trùng theo chuỗi duy nhất, gắn nhãn `priority` (`HIGH_VISIBLE_ON_EN` cho các chuỗi thực sự lộ trên `/en/...` lên đầu).
2. `i18n_issues.json`: danh sách key i18n sai/thiếu kèm vị trí UI.
3. `functional_issues.json`: danh sách lỗi trên các trang chức năng (đảm bảo căn chỉnh đúng cặp `vi_text`–`target_text`).
4. `articles_hard_check.json`: danh sách bài lỗi cứng (redirect, chưa dịch, sót metadata, sót đoạn).
5. `articles_semantic_issues.json`: lỗi ngữ nghĩa nội dung chính của từng bài (đã tách thẻ đề xuất và loại FP).
6. `recommendation_cards_issues.json`: lỗi thẻ đề xuất cuối trang **đã gộp trùng** theo `(locale, vi_text, target_text)` và **chuẩn hóa 100% `suggestion` thành text thay thế trực tiếp**, tách riêng `structural_mismatches`.
7. `README.md`: bảng tổng hợp số liệu mới nhất để Dev nắm bức tranh toàn cảnh ngay khi mở thư mục.

> **Quy chuẩn JSON thống nhất (lấy `articles_semantic_issues.json` làm chuẩn):** Mọi file lỗi dịch (`i18n_issues.json`, `functional_issues.json`, `articles_semantic_issues.json`, `recommendation_cards_issues.json`) đều dùng `summary.total_issues`, `1` item = `1` `locale` (string đơn, không dùng mảng `locales`), và đủ 8 trường lõi: `locale`, `field`, `vi_text`, `target_text`, `severity`, `error_type`, `reason`, `suggestion` (chỉ chứa text thay thế trực tiếp).
---

## Giai đoạn 6: Bảo Trì Khi Có Thay Đổi (Thêm Bài Viết / Thêm Ngôn Ngữ Mới)

Khi website có thêm bài viết hoặc thêm ngôn ngữ mới, **không cần review lại toàn bộ từ đầu**. Chỉ cần chạy bổ sung theo đúng phần thay đổi:

### Trường hợp A — Có thêm bài viết mới (`article` mới)
1. **Cào riêng phần mới:**
   ```bash
   python3 scripts/crawl/02_discover_routes_and_chunks.py
   python3 scripts/crawl/03_download_all_pages.py   # Có resume, tự bỏ qua HTML đã tải
   python3 scripts/crawl/05_extract_articles_and_functional.py
   ```
2. **Kiểm tra bài nào đã xử lý vs bài mới chưa review:**
   ```bash
   python scripts/agy/sync_status.py --save
   python scripts/agy/make_batches.py --only-new
   ```
   (`sync_status.py` đối chiếu `routes.json`, `data/pages/`, `data/articles/by-slug/` với `wave_results.json` để liệt kê chính xác bài đã tải/đã review/chưa review.)
3. **Review phần mới:**
   - Chạy Phase 3a (quét lọc cứng) trên các bài mới.
   - Đưa danh sách bài mới vào batch và giao subagent AGY review (7 ngôn ngữ) theo prompt chuẩn ở Giai đoạn 3b.
4. **Xuất riêng đợt mới, validate & gộp vào bản tổng:**
   - Xuất kết quả riêng của lần chạy mới vào `audit-reports/agy_<run_id>/all-bugs/` và kiểm tra bằng `python scripts/agy/validate_all_bugs.py --dir audit-reports/agy_<run_id>/all-bugs`.
   - Sau khi duyệt xong lần chạy mới, chạy `python scripts/agy/merge_all_bugs.py` để gộp tất cả `agy_*/all-bugs/` vào thư mục tổng `audit-reports/all-bugs/` cho Dev, rồi chạy `python scripts/agy/validate_all_bugs.py --dir audit-reports/all-bugs`.

### Trường hợp B — Có thêm ngôn ngữ mới (vd `th`, `id`, `ru`...)
1. **Khai báo mã ngôn ngữ mới** vào `TARGET_LOCALES` và `LOCALE_NAMES` trong **1 file duy nhất**: [`scripts/config.py`](./scripts/config.py) (toàn bộ script `crawl/` và `agy/` đều đọc từ đây).
2. **Tải dữ liệu ngôn ngữ mới:** Chạy `01_extract_i18n.py` → `03_download_all_pages.py` (các ngôn ngữ cũ đã cache nên chỉ tải ngôn ngữ mới) → `05_extract_articles_and_functional.py`.
3. **Review riêng cặp `vi` ↔ ngôn ngữ mới:** Không chấm lại 7 ngôn ngữ cũ; chỉ giao AGY đối chiếu `vi` với ngôn ngữ mới trên `i18n`, `functional` và `articles`, rồi gộp vào `wave_results.json` và xuất lại `all-bugs/*.json`.

---

## Tài liệu Excel checklist đi kèm (`docs/`)
- [`docs/how_to_review_from_scratch.xlsx`](./docs/how_to_review_from_scratch.xlsx) — Quy trình từng bước xây dựng & review từ con số 0.
- [`docs/how_to_review_incremental.xlsx`](./docs/how_to_review_incremental.xlsx) — Quy trình cập nhật khi có thêm bài viết, thêm ngôn ngữ, hoặc sửa code JS/i18n.
