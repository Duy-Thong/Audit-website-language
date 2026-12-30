# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien`

- **Route:** `/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__thien-vien-truc-lam-tay-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks[2], blocks[6], blocks[7], blocks[9], blocks[10]` | Thiền viện Trúc Lâm Tây Thiên | 죽림 대이전 선원 | `proper_noun_mistranslation` | 'Tây Thiên' bị dịch sai thành '대이전' (trong khi blocks[4], [5] dùng '떠이티엔'), gây sai tên địa danh và thiếu nhất quán. | 죽림 떠이티엔 선원 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[17]` | Chùa Hà Tiên | Hà Tiên寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Hà Tiên') ghép với chữ Hán '寺'. | ハーティエン寺 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[18]` | Chùa Tích Sơn | Tích Sơn寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Tích Sơn') ghép với chữ Hán '寺'. | ティックソン寺 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[17]` | Chùa Hà Tiên | Hà Tiên 사찰 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Hà Tiên') ghép với tiếng Hàn '사찰'. | 하띠엔 사찰 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[18]` | Chùa Tích Sơn | Tích Sơn 사찰 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Tích Sơn') ghép với tiếng Hàn '사찰'. | 띡선 사찰 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[17]` | Chùa Hà Tiên | Hà Tiên寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Hà Tiên') ghép với chữ Hán '寺'. | 河仙寺 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[18]` | Chùa Tích Sơn | Tích Sơn寺 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('Tích Sơn') ghép với chữ Hán '寺'. | 积山寺 |
