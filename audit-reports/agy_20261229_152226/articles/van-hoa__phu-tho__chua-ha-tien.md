# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-ha-tien`

- **Route:** `/van-hoa/phu-tho/chua-ha-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-ha-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-ha-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-ha-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-ha-tien | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-ha-tien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description / blocks[7]` | Thánh Mẫu Lăng Thị Tiêu | 圣母女郎氏娇 | `mistranslation_proper_noun` | Dịch sai tên nhân vật lịch sử 'Lăng Thị Tiêu' thành '女郎氏娇' (Nữ Lang Thị Kiều). | Sửa thành '圣母凌氏椒' (hoặc '圣母凌氏箫'). |
| `ko` | 🟡 MEDIUM | `description / blocks[8]` | sư Tịnh Huân | 딘후언 스님 | `mistranslation_proper_noun` | Phiên âm sai pháp danh 'Tịnh Huân' thành '딘후언' (dễ nhầm với Đình/Định). | Sửa thành '띤후언 스님'. |
| `de` | 🔵 LOW | `blocks[9]` | khi đến lễ Phật và vãn cảnh tại Chùa Hà Tiên. | die zur Buddhaverehrung und zum Besichtigung der Landschaft zur Pagode Hà Tiên kommen. | `grammar` | Sai giống mạo từ tiếng Đức: 'Besichtigung' là giống cái nên phải dùng 'zur', không dùng 'zum'. | Sửa 'zum Besichtigung' thành 'zur Besichtigung'. |
