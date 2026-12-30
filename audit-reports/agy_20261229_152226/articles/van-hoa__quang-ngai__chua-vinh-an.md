# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-vinh-an`

- **Route:** `/van-hoa/quang-ngai/chua-vinh-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-vinh-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-vinh-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-vinh-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-vinh-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-vinh-an | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-vinh-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-vinh-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-vinh-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-vinh-an | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[10], blocks[18]` | Nhà trưng bày Đội Hoàng Sa Bắc Hải | 박사 북해 황사대 전시관 | `mistranslation` | Tên địa danh bị dịch sai/thêm từ '박사' (tiến sĩ) không có trong bản gốc tiếng Việt. | Sửa thành '호앙사-박하이 해대 전시관' (hoặc '황사 북해대 전시관'). |
| `en` | 🟡 MEDIUM | `headings[4], blocks[9], blocks[11]` | con nghê đá cổ | Ancient Stone Nghi / ancient stone nghi | `cultural_term_typo` | Từ 'nghê' (linh vật truyền thống) bị viết sai chính tả thành 'nghi' trong tiếng Anh. | Sửa thành 'nghê' (hoặc 'nghe' / 'stone mythical lion-dog (nghê)'). |
| `fr` | 🟡 MEDIUM | `blocks[8]` | binh phu Hải đội Hoàng Sa | les coolies de la Flotte de Hoàng Sa | `cultural_term_mistranslation` | Dịch 'binh phu' thành 'coolies' (cu li) mang sắc thái miệt thị và không chính xác về mặt lịch sử. | Dịch thành 'les soldats et marins de la Flotte de Hoàng Sa'. |
| `fr` | 🟡 MEDIUM | `description, headings[3..4], blocks[5..12]` | Chùa Vĩnh Ân | Le pagode Vĩnh Ân / du pagode Vĩnh Ân / au pagode Vĩnh Ân | `grammar_gender` | Danh từ 'pagode' trong tiếng Pháp là giống cái (la pagode), nhưng toàn bài dùng sai mạo từ giống đực 'le/du/au'. | Đổi tất cả 'le pagode', 'du pagode', 'au pagode' thành 'la pagode', 'de la pagode', 'à la pagode'. |
| `en` | 🔵 LOW | `blocks[7]` | vách đá vôi và tam hợp chất | limestone walls, and tam hop chat | `untranslated_term` | Thuật ngữ vật liệu xây dựng 'tam hợp chất' để nguyên tiếng Việt không dấu, người đọc tiếng Anh khó hiểu. | Dịch hoặc chú thích thành 'traditional lime-sand-molasses mortar (tam hợp chất)'. |
| `es` | 🔵 LOW | `blocks[7]` | vách đá vôi và tam hợp chất | paredes de caliza y tam hợp chất | `untranslated_term` | Cụm từ tiếng Việt 'tam hợp chất' bị sót nguyên văn giữa câu tiếng Tây Ban Nha. | Dịch hoặc giải thích là 'mortero tradicional (tam hợp chất)'. |
