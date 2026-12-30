# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-khai-minh`

- **Route:** `/van-hoa/thanh-hoa/chua-khai-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-khai-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-khai-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-khai-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-khai-minh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-khai-minh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-khai-minh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-khai-minh | 🔵 LOW | 4 | 0 | 0 | 4 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-khai-minh | 🔵 LOW | 4 | 0 | 0 | 4 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-khai-minh | 🔵 LOW | 3 | 0 | 0 | 3 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Thiên Phúc寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | ティエンフック寺 |
| `ja` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Nam | Khải Nam寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | カイナム寺 |
| `ja` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên祠 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '祠' trong tiếng Nhật. | コーティエン廟 |
| `ko` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Thiên Phúc 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 티엔 푹 사원 |
| `ko` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Nam | Khải Nam 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 카이남 사원 |
| `ko` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên 사당 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사당'. | 꼬띠엔 사당 |
| `zh` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Thiên Phúc寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 天福寺 |
| `zh` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Nam | Khải Nam寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 凯南寺 |
| `zh` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên庙 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '庙' trong tiếng Trung. | 姑仙庙 |
| `de` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Chùa Thiên Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Thiên Phúc |
| `de` | 🔵 LOW | `headings[15] / blocks[24]` | Thiền viện Trúc Lâm Hàm Rồng | Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Danh từ chung 'Thiền viện' chưa được dịch sang tiếng Đức. | Zen-Kloster Trúc Lâm Hàm Rồng |
| `de` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Nam | Chùa Khải Nam | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Khải Nam |
| `de` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Đức. | Tempel der Fee Cô Tiên |
| `es` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Chùa Thiên Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Thiên Phúc |
| `es` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Nam | Chùa Khải Nam | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Khải Nam |
| `es` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Tây Ban Nha. | Templo Cô Tiên |
| `fr` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thiên Phúc | Chùa Thiên Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Thiên Phúc |
| `fr` | 🔵 LOW | `headings[15] / blocks[24]` | Thiền viện Trúc Lâm Hàm Rồng | Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Danh từ chung 'Thiền viện' chưa được dịch sang tiếng Pháp. | Monastère Zen Trúc Lâm Hàm Rồng |
| `fr` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Nam | Chùa Khải Nam | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Khải Nam |
| `fr` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Pháp. | Temple de Cô Tiên |
