# Tất Cả Lỗi Cần Fix (Deep Culture i18n & Content Audit — Đã làm sạch QA v3)

Dev chỉ cần check các file JSON trong thư mục này để xử lý toàn bộ lỗi (**6,543 đầu mục**), không cần mở từng thư mục `articles/`, `i18n/` hay `functional/`.

| File | Phạm vi | Số lượng lỗi | Ghi chú |
|---|---|---:|---|
| [hardcoded_js_issues.json](hardcoded_js_issues.json) | Chuỗi tiếng Việt hardcode trong JS | `480` chuỗi duy nhất | Đã gộp trùng từ 755, bỏ 47 FP (`viLabel`, nhãn song ngữ, từ điển `{vi,en}`, `===`), kèm route hiển thị |
| [i18n_issues.json](i18n_issues.json) | Từ điển i18n (7 nhóm) | `161` dòng (`146` HIGH, `13` MEDIUM, `2` LOW) | Đã khôi phục 3 key `restore.workspace.shareTitle` |
| [functional_issues.json](functional_issues.json) | 9 trang chức năng | `226` dòng (`129` CRITICAL, `97` HIGH) | Đã bổ sung 16 lỗi `/dong-chay-thoi-gian` & chuẩn hóa nhãn |
| [articles_hard_check.json](articles_hard_check.json) | Lỗi cứng 668 bài viết (3a) | `1` redirect, `72` chưa dịch, `78` sót meta, `51` sót đoạn | Ưu tiên fix trước khi sửa ngữ nghĩa |
| [articles_semantic_issues.json](articles_semantic_issues.json) | Ngữ nghĩa nội dung chính bài viết (3b) | `578` bài / `3.194` lỗi (`673` HIGH, `1.808` MEDIUM, `713` LOW) | Đã bỏ 123 FP desc cắt `...`, sửa index & thêm 190 lỗi CJK/EN |
| [recommendation_cards_issues.json](recommendation_cards_issues.json) | Thẻ đề xuất cuối trang (đã gộp trùng) | `2.249` lỗi thẻ + `31` lỗi cấu trúc | 100% `suggestion` đã chuẩn hóa thành text thay thế trực tiếp |
