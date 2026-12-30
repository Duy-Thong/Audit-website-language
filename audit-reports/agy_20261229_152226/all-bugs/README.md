# Tất Cả Lỗi Cần Fix (Deep Culture i18n & Content Audit)

Dev chỉ cần check các file JSON trong thư mục này để xử lý toàn bộ lỗi, không cần mở từng thư mục `articles/`, `i18n/` hay `functional/`.

| File | Phạm vi | Số lượng lỗi | Ghi chú |
|---|---|---:|---|
| [hardcoded_js_issues.json](hardcoded_js_issues.json) | Chuỗi tiếng Việt hardcode trong JS | `755` chuỗi (`20` chunks) | Chuyển sang i18n key |
| [i18n_issues.json](i18n_issues.json) | Từ điển i18n (7 nhóm) | `158` dòng (`143` HIGH, `13` MED, `2` LOW) | Sửa trực tiếp trong file locale JSON |
| [functional_issues.json](functional_issues.json) | 9 trang chức năng | `210` dòng (`129` CRIT, `81` HIGH) | Bao gồm chuỗi hardcode/CMS trên trang |
| [articles_hard_check.json](articles_hard_check.json) | Lỗi cứng 668 bài viết (3a) | `1` redirect, `72` chưa dịch, `78` sót meta, `51` sót 1–4 đoạn | Ưu tiên fix trước khi sửa ngữ nghĩa |
| [articles_semantic_issues.json](articles_semantic_issues.json) | Ngữ nghĩa nội dung chính bài viết (3b) | `568` bài / `3.134` lỗi (`703` HIGH, `1.704` MED, `727` LOW) | Đã loại bỏ phần thẻ đề xuất lặp |
| [recommendation_cards_issues.json](recommendation_cards_issues.json) | Thẻ đề xuất cuối trang (đã gộp trùng) | `1.603` lỗi duy nhất (từ `3.900` dòng lặp) | Sửa 1 lần ở tiêu đề/card dùng chung |
