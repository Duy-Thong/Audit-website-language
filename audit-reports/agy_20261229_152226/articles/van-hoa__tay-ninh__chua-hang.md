# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-hang`

- **Route:** `/van-hoa/tay-ninh/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-hang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-hang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[5], blocks[8]` | Chùa Hang | 사당(Chùa Hang) | `wrong_cultural_term` | Dịch nhầm 'Chùa Hang' (chùa Phật giáo) thành '사당' (miếu/từ đường), không nhất quán với tiêu đề '항 사찰'. | 항 사찰(Chùa Hang) |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quan Âm) với chữ Hán (寺). | 観音寺 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quan Âm) với tiếng Hàn (사찰). | 관음 사찰 |
| `zh` | 🟡 MEDIUM | `headings[13], blocks[21]` | Chùa Thiền Lâm (Chùa Gò Kén) | 禅林寺（高棉丘寺） | `wrong_place_name` | Dịch sai tên 'Chùa Gò Kén' thành '高棉丘寺' (chùa Gò Cao Miên / Khmer). | 禅林寺（鹅茧寺） |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quan Âm) với chữ Hán (寺). | 观音寺 |
