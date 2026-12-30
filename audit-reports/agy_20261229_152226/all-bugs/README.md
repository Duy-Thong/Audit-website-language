# Tất Cả Lỗi Cần Fix (Deep Culture i18n & Content Audit)

Dev chỉ cần check các file JSON trong thư mục này để xử lý toàn bộ lỗi, không cần mở từng thư mục ,  hay .

| File | Phạm vi | Số lượng lỗi | Ghi chú |
|---|---|---:|---|
| [hardcoded_js_issues.json](hardcoded_js_issues.json) | Chuỗi tiếng Việt hardcode trong JS |  chuỗi ( chunks) | Chuyển sang i18n key |
| [i18n_issues.json](i18n_issues.json) | Từ điển i18n (7 nhóm) |  dòng ( HIGH,  MED,  LOW) | Sửa trực tiếp trong file locale JSON |
| [functional_issues.json](functional_issues.json) | 9 trang chức năng |  dòng ( CRIT,  HIGH) | Bao gồm chuỗi hardcode/CMS trên trang |
| [articles_hard_check.json](articles_hard_check.json) | Lỗi cứng 668 bài viết (3a) |  redirect,  chưa dịch,  sót meta,  sót 1–4 đoạn | Ưu tiên fix trước khi sửa ngữ nghĩa |
| [articles_semantic_issues.json](articles_semantic_issues.json) | Ngữ nghĩa nội dung chính bài viết (3b) |  bài /  lỗi ( HIGH,  MED,  LOW) | Đã loại bỏ phần thẻ đề xuất lặp |
| [recommendation_cards_issues.json](recommendation_cards_issues.json) | Thẻ đề xuất cuối trang (đã gộp trùng) |  lỗi duy nhất (từ  dòng lặp) | Sửa 1 lần ở tiêu đề/card dùng chung |
