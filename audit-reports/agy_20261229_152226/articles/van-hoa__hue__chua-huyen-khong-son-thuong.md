# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/chua-huyen-khong-son-thuong`

- **Route:** `/van-hoa/hue/chua-huyen-khong-son-thuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/chua-huyen-khong-son-thuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__chua-huyen-khong-son-thuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-huyen-khong-son-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/chua-huyen-khong-son-thuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/chua-huyen-khong-son-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/chua-huyen-khong-son-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-huyen-khong-son-thuong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/chua-huyen-khong-son-thuong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/chua-huyen-khong-son-thuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[11]` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 | `wrong_proper_noun` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (lặp lại ở blocks[24]). | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La Village | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trong tiêu đề tiếng Anh (lặp lại ở blocks[17]). | Bao La Bamboo Weaving Village |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La村 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trước 'Bao La村' (lặp lại ở blocks[17]). | バオラ竹編み村 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La 마을 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trong tiêu đề tiếng Hàn (lặp lại ở blocks[17]). | 바오라 대나무 공예 마을 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La村 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trước 'Bao La村' (lặp lại ở blocks[17]). | 包罗编织村 |
| `de` | 🔵 LOW | `blocks[9]` | những hồ nước, cầu nhỏ, am, đình và khoảng vườn | Teiche, kleine Brücken, Am, Đình und Gärten | `untranslated_fragment` | Danh từ chung tiếng Việt 'am', 'đình' bị để nguyên giữa câu tiếng Đức không giải thích. | Teiche, kleine Brücken, kleine Schreine, Pavillons und Gärten |
| `fr` | 🔵 LOW | `blocks[9]` | những hồ nước, cầu nhỏ, am, đình và khoảng vườn | des étangs, de petits ponts, des am, des đình et des jardins | `untranslated_fragment` | Danh từ chung tiếng Việt 'am', 'đình' bị để nguyên giữa câu tiếng Pháp không giải thích. | des étangs, de petits ponts, des ermitages, des pavillons et des jardins |
