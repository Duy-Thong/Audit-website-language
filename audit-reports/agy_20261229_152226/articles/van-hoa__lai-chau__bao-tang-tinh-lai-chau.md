# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/bao-tang-tinh-lai-chau`

- **Route:** `/van-hoa/lai-chau/bao-tang-tinh-lai-chau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/bao-tang-tinh-lai-chau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__bao-tang-tinh-lai-chau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/bao-tang-tinh-lai-chau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[9], blocks[18]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi Temple | `untranslated_fragment` | Chỉ dịch chữ 'Đền' thành 'Temple', sót cụm tiếng Việt 'thờ Vua Lê Lợi'. | King Le Loi Temple |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[18]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi祠 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Lê Lợi' ghép với Hán tự '祠'. | 黎利王祠 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[18]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi 사당 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Lê Lợi' ghép với Hangul '사당'. | 레러이 왕 사당 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[18]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi庙 | `untranslated_fragment` | Sót cụm tiếng Việt 'thờ Vua Lê Lợi' ghép với Hán tự '庙'. | 黎利王庙 |
| `ja` | 🔵 LOW | `headings[8], blocks[17]` | Chùa Linh Sơn | Linh Sơn寺 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Linh Sơn' với Hán tự '寺'. | リンソン寺 |
| `ko` | 🔵 LOW | `headings[8], blocks[17]` | Chùa Linh Sơn | Linh Sơn 사찰 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Linh Sơn' với Hangul '사찰'. | 린선 사원 |
| `zh` | 🔵 LOW | `headings[8], blocks[17]` | Chùa Linh Sơn | Linh Sơn寺 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Linh Sơn' với Hán tự '寺'. | 灵山寺 |
