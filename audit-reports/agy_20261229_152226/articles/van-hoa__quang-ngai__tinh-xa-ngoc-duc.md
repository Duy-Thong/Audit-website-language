# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/tinh-xa-ngoc-duc`

- **Route:** `/van-hoa/quang-ngai/tinh-xa-ngoc-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/tinh-xa-ngoc-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__tinh-xa-ngoc-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/tinh-xa-ngoc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành 'ヴィンアン寺' hoặc '永安寺'. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn '사찰' trong phần địa điểm gần đây. | Đổi thành '빈언 사찰'. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[12]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành '永安寺'. |
| `es` | 🔵 LOW | `blocks[5]` | Được thành lập năm 1972 bởi Hòa thượng Giác Lượng, tịnh xá đến nay vẫn là nơi sinh hoạt Phật giáo | Fundada en 1972 por el Venerable Giác Lượng, el tịnh xá sigue siendo hasta hoy un lugar de práctica budista | `grammar` | Không nhất quán giống ngữ pháp: phân từ 'Fundada' (giống cái) đi với mạo từ 'el tịnh xá' (giống đực). | Thống nhất dùng 'la tịnh xá' hoặc 'Fundado ... el tịnh xá'. |
