# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-pho-do`

- **Route:** `/van-hoa/ha-tinh/chua-pho-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-pho-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-pho-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-pho-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-pho-do | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks` | Chùa Phổ Độ | 포득사 | `wrong_name` | Dịch sai âm Hán-Hàn tên chùa: '포득사' nghĩa là Phổ Đức Tự, trong khi 'Phổ Độ' là '포도사'. **→ Gợi ý:** Sửa '포득사' thành '포도사' trên toàn bài. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[21]` | Chùa Thanh Quang | タインヴァン寺 | `wrong_name` | Phiên âm sai 'Thanh Quang' thành 'タインヴァン' (Thanh Vân). **→ Gợi ý:** Sửa thành 'タインクアン寺' hoặc '清光寺'. |
| `ja` | 🟡 MEDIUM | `headings[13], blocks[23]` | Chùa Kim Quang | 金光学寺 | `wrong_name` | Thêm thừa chữ '学' vào tên chùa 'Kim Quang'. **→ Gợi ý:** Sửa thành '金光寺'. |
