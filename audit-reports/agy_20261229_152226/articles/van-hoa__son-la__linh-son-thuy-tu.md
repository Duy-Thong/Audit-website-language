# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/linh-son-thuy-tu`

- **Route:** `/van-hoa/son-la/linh-son-thuy-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/linh-son-thuy-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__linh-son-thuy-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/linh-son-thuy-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/linh-son-thuy-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6], blocks[7]` | ngôi miếu | kleine Pagode / alte Pagode | `cultural_term` | Dịch sai thuật ngữ 'ngôi miếu' (thờ thần sông, thần núi) thành 'Pagode' (chùa Phật giáo). | kleiner Schrein / alter Schrein |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ祠 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (祠). | ハー祠 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han祠 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (祠). | ナン・ハン祠 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ 사당 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (사당). | 하 사당 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han 사당 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (사당). | 낭한 사당 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Nghi lễ Gội đầu Lúng Ta | Lúng Ta洗头仪式 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Lúng Ta) với chữ Hán trong câu tiếng Trung. | “隆塔”洗头仪式 |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6]` | đồi Pú Nghịu | Pú Nghịu山丘 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu (Pú Nghịu) với chữ Hán (山丘) trong câu tiếng Trung. | 布议乌山丘 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ庙 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (庙). | 下祠 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han庙 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (庙). | 娘罕祠 |
