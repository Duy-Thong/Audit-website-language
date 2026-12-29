# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/chua-thien-mu`

- **Route:** `/van-hoa/hue/chua-thien-mu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/chua-thien-mu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__chua-thien-mu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-thien-mu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/chua-thien-mu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/chua-thien-mu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/chua-thien-mu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-thien-mu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/chua-thien-mu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/chua-thien-mu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `description` | Chùa Thiên Mụ là một trong những ngôi cổ tự tiêu biểu | Le pagode Thiên Mụ est l'un des anciens temples les plus emblématiques | `grammar_gender` | Sai giống danh từ tiếng Pháp: 'pagode' là giống cái ('la pagode'), nhưng toàn bộ description và blocks[4..13] đều dùng giống đực ('le pagode', 'un pagode', 'du pagode', 'au pagode'). | Đổi toàn bộ 'le/un/du/au pagode' thành 'la/une/de la/à la pagode'. |
| `ja` | 🟠 HIGH | `headings[10]` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 | `wrong_proper_noun` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (lặp lại ở blocks[22]). | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân Village | `untranslated_fragment` | Từ tiếng Việt 'hương' bị sót nguyên dạng trong tiêu đề tiếng Anh (lặp lại ở blocks[16]). | Thủy Xuân Incense Village |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `untranslated_fragment` | Từ tiếng Việt 'hương' bị sót nguyên dạng trước 'Thủy Xuân村' (lặp lại ở blocks[16]). | トゥイスアン線香村 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân 마을 | `untranslated_fragment` | Từ tiếng Việt 'hương' bị sót nguyên dạng trong tiêu đề tiếng Hàn (lặp lại ở blocks[16]). | 투이쑤언 향촌 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `untranslated_fragment` | Từ tiếng Việt 'hương' bị sót nguyên dạng trước 'Thủy Xuân村' (lặp lại ở blocks[16]). | 水春香村 |
