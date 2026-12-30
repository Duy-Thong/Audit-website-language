# Tất Cả Lỗi Cần Fix (Deep Culture i18n & Content Audit — Đã lọc sạch FP)

Dev chỉ cần check các file JSON trong thư mục này để xử lý toàn bộ lỗi (**5,874 đầu mục**), không cần mở từng thư mục `articles/`, `i18n/` hay `functional/`.

| File | Phạm vi | Số lượng lỗi | Ghi chú |
|---|---|---:|---|
| [hardcoded_js_issues.json](hardcoded_js_issues.json) | Chuỗi tiếng Việt hardcode trong JS | `480` chuỗi duy nhất | Gắn nhãn `priority`: ưu tiên `50` `HIGH_VISIBLE_ON_EN` lộ trên `/en/` |
| [i18n_issues.json](i18n_issues.json) | Từ điển i18n (7 nhóm) | `161` dòng (`146` HIGH, `13` MEDIUM, `2` LOW) | Khớp 100% với `data/i18n/*.json` |
| [functional_issues.json](functional_issues.json) | 9 trang chức năng | `226` dòng (`129` CRITICAL, `97` HIGH) | Đã căn chỉnh đúng cặp `vi_text`–`target_text` |
| [articles_hard_check.json](articles_hard_check.json) | Lỗi cứng 668 bài viết (3a) | `1` redirect, `72` chưa dịch, `78` sót meta, `51` sót đoạn | Ưu tiên fix trước khi sửa ngữ nghĩa |
| [articles_semantic_issues.json](articles_semantic_issues.json) | Ngữ nghĩa nội dung chính bài viết (3b) | `546` bài / `2.671` lỗi (`673` HIGH, `1.635` MEDIUM, `363` LOW) | Đã bỏ `128` CJK trong ngoặc, `46` Hanja trong ngoặc, tách `349` NFD |
| [recommendation_cards_issues.json](recommendation_cards_issues.json) | Thẻ đề xuất cuối trang (đã gộp trùng) | `2.100` lỗi thẻ + `34` lỗi cấu trúc | Đã bỏ `142` ca chỉ khác dấu ở `en`/`es`; 0 NO-OP, 100% text thay thế |
