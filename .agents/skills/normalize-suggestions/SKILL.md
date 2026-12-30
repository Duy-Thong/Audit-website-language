---
name: normalize-suggestions
description: >-
  Chuẩn hóa trường `suggestion` trong các file báo cáo `all-bugs/*.json` để 100%
  chỉ chứa bản dịch thay thế trực tiếp (không có câu hướng dẫn, không cắt `...`,
  không NO-OP), tách 1 item = 1 locale khi cần, và dùng AGY/subagents tự đọc
  ngữ cảnh để dịch trực tiếp (không dùng API dịch hay script tự dịch).
---

# Skill: Chuẩn Hóa `suggestion` Thành Bản Dịch Trực Tiếp (`all-bugs/*.json`)

## Mục tiêu
Đảm bảo mọi item trong `audit-reports/<run_id>/all-bugs/*.json` (`functional_issues.json`, `i18n_issues.json`, `articles_semantic_issues.json`, `recommendation_cards_issues.json`) có trường `suggestion`:
1. **Chỉ chứa bản dịch/text thay thế chuẩn**, có thể replace trực tiếp vào code/CMS.
2. **Không chứa câu hướng dẫn/giải thích** (vd: `"Dịch nội dung ... sang ngôn ngữ đích"`, `"Dịch sang German..."`, `"Chuyển tự/dịch..."`, `"Chuẩn hóa/dịch lại..."`).
3. **Không bị cắt cụt `...`** (trừ khi bản `vi_text` gốc trên website thực sự kết thúc bằng `...`). Nếu bị cắt do render Markdown, phải đọc bản đầy đủ từ `data/`.
4. **Không rỗng, không NO-OP** (`suggestion != target_text`).
5. **1 item = 1 locale**: Nếu 1 item đang gộp nhiều locale trong `locales` (vd `["de", "en", "es", "fr", "ja", "ko", "zh"]`), tách thành từng item riêng theo từng `locale` để mỗi item có đúng 1 chuỗi `suggestion` tương ứng.

---

## Quy chuẩn JSON thống nhất (lấy `articles_semantic_issues.json` làm chuẩn)
- Mọi item lỗi dịch (`i18n`, `functional`, `articles_semantic`, `recommendation_cards`) đều dùng **1 item = 1 `locale` (chuỗi đơn, không dùng mảng `locales`)** và giữ đúng **8 trường lõi**:
  `locale`, `field`, `vi_text`, `target_text`, `severity`, `error_type`, `reason`, `suggestion`
  *(kèm trường định vị riêng nếu có: `key`/`source_group`/`location` cho i18n; `page_slug`/`route`/`location` cho functional; `routes`/`repeat_count` cho recommendation_cards)*.
- `summary` dùng khóa `total_issues` thống nhất (cùng `by_severity`, `by_error_type`...).

---

## Nguyên tắc bắt buộc
- **KHÔNG dùng API dịch** (Google Translate, DeepL, v.v.) và **KHÔNG viết Python script để tự sinh bản dịch**.
- **AGY (hoặc `self` subagent) phải tự đọc trực tiếp** `vi_text`, `target_text`, `field`, `location`, `reason` (và đọc thêm file gốc trong `data/` nếu thiếu ngữ cảnh hoặc bị cắt `...`) rồi tự dịch chuẩn theo văn hóa & thuật ngữ Việt Nam của Deep Culture.
- **Python chỉ được dùng cho việc cơ học**:
  - Quét lọc các item chưa đạt chuẩn (`non-clean`) và tách các item đa locale thành danh sách cần dịch (`todo`).
  - Gộp kết quả đã dịch từ các file JSON vào file `all-bugs/*.json` đích, cập nhật lại `summary` (`total_rows`, `by_severity`, `by_page_slug`, `by_error_type`, v.v.), và kiểm tra lại 0% lỗi sót.

---

## Quy trình thực hiện

### Bước 1: Quét kiểm tra & tách danh sách cần dịch
Chạy script kiểm tra trên file đích (ví dụ `functional_issues.json`) để phân loại:
- `clean`: `suggestion` đã là bản dịch đầy đủ, khác `target_text`, `len(locales) == 1`.
- `truncated`: `suggestion` kết thúc bằng `...` trong khi dữ liệu gốc trong `data/` đầy đủ hơn → đọc `vi_text` đầy đủ từ `data/`.
- `instruction` / `empty` / `noop`: `suggestion` chứa từ khóa hướng dẫn (`dịch`, `chuyển`, `chuẩn hóa`, `sửa`, `đổi`, `kiểm tra`, `hoặc`, `→`, v.v.) hoặc rỗng hoặc trùng `target_text`.
- Nếu item có `len(locales) > 1`: tách thành N item (`locales: [loc]`), giữ nguyên các trường metadata khác (`page_slug`, `route`, `severity`, `field`, `location`, `vi_text`, `target_text`, `error_type`, `reason`).

Xuất danh sách cần dịch ra file tạm trong thư mục scratch của hội thoại (không lưu rác vào repo).

### Bước 2: Chia nhỏ & giao AGY (`self` subagent) đọc dịch trực tiếp
- Nếu số lượng ít (≤ 30–40 chuỗi): AGY có thể dịch trực tiếp hoặc chia 2–4 nhóm theo `page_slug` / `locale`.
- Nếu số lượng nhiều (hàng trăm chuỗi): chia batch (~40–60 item/batch theo `page_slug` hoặc theo `locale`) và chạy song song các **`self` subagent** (không dùng `research` vì `research` không ghi được file).
- **Quy tắc dịch cho subagent:**
  - Giữ đúng văn phong UI/CMS (tiêu đề viết hoa/title case tương ứng `vi_text`, đoạn mô tả dịch tự nhiên, giữ nguyên tên thương hiệu `Deep Culture`, biến placeholder `{...}` nếu có).
  - Với tiếng Nhật (`ja`), Hàn (`ko`), Trung (`zh`): chuyển tự/dịch chuẩn tên địa danh/di tích Việt Nam, **tuyệt đối không để sót chữ Việt có dấu** (trừ số hiệu văn bản hành chính nếu có), và trong `ko` **không để sót chữ Hán** ngoài ngoặc.
  - Ghi kết quả ra file JSON trong scratch (`[{"id": ..., "suggestion": "..."}]`), không chỉ trả lời qua tin nhắn.

### Bước 3: Gộp kết quả, cập nhật `summary` & kiểm chứng lại
- Đọc lại các file kết quả từ subagent, map vào danh sách item đã tách theo `locale`.
- Cập nhật lại `summary` ở đầu file JSON (`total_rows`, `by_severity`, `by_page_slug`/`by_source_group`, `by_error_type`).
- Ghi đè file `all-bugs/<target>.json` (giữ format `indent=2`, `ensure_ascii=False`).
- Chạy lại bước quét kiểm tra để xác nhận: `Non-clean = 0`, `Empty = 0`, `NO-OP = 0`, mọi item đều `len(locales) == 1`.
