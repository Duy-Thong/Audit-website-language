# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/ban-cat-cat`

- **Route:** `/van-hoa/lao-cai/ban-cat-cat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/ban-cat-cat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__ban-cat-cat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/ban-cat-cat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/ban-cat-cat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/ban-cat-cat | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/ban-cat-cat | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/ban-cat-cat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/ban-cat-cat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/ban-cat-cat | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm phường Sa Pa khoảng 2–3 km | 사파 중심지에서 약 23km 떨어져 있습니다. | `WRONG_NUMBER` | Mất dấu gạch ngang khiến khoảng cách "2–3 km" bị dịch sai thành "23km". | 사파 중심지에서 약 2~3km 떨어져 있습니다. |
| `zh` | 🔵 LOW | `blocks[7]` | Đời sống truyền thống của cộng đồng gắn với trồng lúa, ngô, chăn nuôi và các nghề thủ công. | 社区的傳統生活与种植水稻、玉米、畜牧以及各种手工艺紧密相连。 | `MIXED_SCRIPT` | Lẫn chữ Hán phồn thể "傳統" trong văn bản tiếng Trung giản thể. | 社区的传统生活与种植水稻、玉米、畜牧以及各种手工艺紧密相连。 |
