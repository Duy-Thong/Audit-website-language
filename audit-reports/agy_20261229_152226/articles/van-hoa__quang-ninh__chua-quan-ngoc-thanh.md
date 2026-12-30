# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-quan-ngoc-thanh`

- **Route:** `/van-hoa/quang-ninh/chua-quan-ngoc-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-quan-ngoc-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-quan-ngoc-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-quan-ngoc-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[4], blocks[9], blocks[11]` | huyệt đan sa | 丹田の穴 | `wrong_cultural_term` | Dịch sai thuật ngữ Đạo giáo "đan sa" (丹砂 - chu sa/đan sa) thành "丹田" (đan điền). | 丹砂穴 |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[13..15]` | Đền An Biên / Chùa Bắc Mã / Chùa Quỳnh Lâm | An Biên祠 / Bắc Mã寺 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Nhật. | アンビエン祠 / バクマー寺 / クインラム寺 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[13..15]` | Đền An Biên / Chùa Bắc Mã / Chùa Quỳnh Lâm | An Biên 사당 / Bắc Mã 사찰 / Quỳnh Lâm 사찰 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hangul trong bản tiếng Hàn. | 안비엔 사당 / 박마 사찰 / 꾸인럼 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[13..15]` | Đền An Biên / Chùa Bắc Mã / Chùa Quỳnh Lâm | An Biên庙 / Bắc Mã寺 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Trung. | 安边祠 / 北马寺 / 琼林寺 |
