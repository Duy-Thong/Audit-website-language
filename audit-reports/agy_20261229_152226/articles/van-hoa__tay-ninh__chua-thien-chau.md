# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-thien-chau`

- **Route:** `/van-hoa/tay-ninh/chua-thien-chau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-thien-chau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-thien-chau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-thien-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-thien-chau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-thien-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-chau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-thien-chau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-thien-chau | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Thiên Khánh / Chùa Bình An | Thiên Khánh寺 / Bình An寺 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' trong phần địa điểm gần đây. | ティエンカイン寺 / ビンアン寺 |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[12]` | phường Long An | 롱안坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 (hoặc 롱안구) |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Thiên Khánh / Chùa Bình An | Thiên Khánh 사찰 / Bình An 사찰 | `mixed_script` | Sót tiếng Việt có dấu ghép với '사찰' trong phần địa điểm gần đây. | 티엔카인 사찰 / 빈안 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Thiên Khánh / Chùa Bình An / Khu Di tích Chiến thắng Ấp Bắc | Thiên Khánh寺 / Bình An寺 / Ấp Bắc胜利遗址区 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán trong phần địa điểm gần đây. | 天庆寺 / 平安寺 / 邑北胜利遗址区 |
| `de` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Thiên Khánh / Chùa Bình An | Chùa Thiên Khánh / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Thiên Khánh / Pagode Bình An |
| `es` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Thiên Khánh / Chùa Bình An | Chùa Thiên Khánh / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagoda'. | Pagoda Thiên Khánh / Pagoda Bình An |
| `fr` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Thiên Khánh / Chùa Bình An | Chùa Thiên Khánh / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Thiên Khánh / Pagode Bình An |
