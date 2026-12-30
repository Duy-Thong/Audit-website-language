# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/thanh-that-ly-son`

- **Route:** `/van-hoa/quang-ngai/thanh-that-ly-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/thanh-that-ly-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__thanh-that-ly-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/thanh-that-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/thanh-that-ly-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/thanh-that-ly-son | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/thanh-that-ly-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/thanh-that-ly-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/thanh-that-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/thanh-that-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[14]` | Nhà trưng bày Đội Hoàng Sa Bắc Hải | 박사 북해 황사대 전시관 | `mistranslation` | Tên riêng 'Đội Hoàng Sa Bắc Hải' bị dịch sai/hỏng chữ 'Bắc' thành '박사' (tiến sĩ) kèm '북해'. | Đổi thành '황사 박하이 대 전시관' hoặc '북해 황사대 전시관'. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành 'ヴィンアン寺' hoặc '永安寺'. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn '사찰' trong phần địa điểm gần đây. | Đổi thành '빈언 사찰'. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành '永安寺'. |
| `fr` | 🔵 LOW | `blocks[5]` | mang những đặc điểm kiến trúc thánh thất được xây dựng theo quy định của Hội Thánh. | les caractéristiques architecturales des saint-sièges construites selon les règles de l'Église. | `grammar` | Sai giống ngữ pháp: 'saint-sièges' là giống đực số nhiều nhưng phân từ 'construites' lại chia giống cái. | Sửa 'construites' thành 'construits'. |
