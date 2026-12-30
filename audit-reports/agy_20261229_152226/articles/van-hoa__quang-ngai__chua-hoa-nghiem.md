# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-hoa-nghiem`

- **Route:** `/van-hoa/quang-ngai/chua-hoa-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-hoa-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-hoa-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-hoa-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-hoa-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-hoa-nghiem | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-hoa-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-hoa-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-hoa-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-hoa-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[2], blocks[4]` | Chùa Hoa Nghiêm, ngôi chùa gắn với dấu ấn Thiền sư Trí Lương ở Quảng Ngãi | 꽝응아이의 티엔 사사 찌르엉의 흔적이 깃든 호아응히엠 사찰 | `cultural_term_error` | Dịch sai danh xưng 'Thiền sư' thành '티엔 사사' (vô nghĩa trong tiếng Hàn) thay vì '선사'. | 꽝응아이의 찌르엉 선사의 흔적이 깃든 호아응히엠 사찰 |
| `de` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[12]` | hệ rồng chầu | Drachenprozession / Drachenprozessionssystem | `mistranslation` | 'Rồng chầu' là hình tượng đôi rồng chầu vào giữa (flankierende Drachen), không phải 'Drachenprozession' (đoàn rước rồng). | flankierende Drachen / System flankierender Drachen |
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phổ Quang / Nhà thờ Quảng Ngãi | Phổ Quang寺 / Quảng Ngãi大聖堂 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Kanji '寺' và '大聖堂' ở phần Địa điểm gần đây. | 普光寺 / クアンガイ大聖堂 |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phổ Quang / Nhà thờ Quảng Ngãi | Phổ Quang 사찰 / Quảng Ngãi 대성당 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Hangul '사찰' và '대성당' ở phần Địa điểm gần đây. | 포광 사찰 / 꽝응아이 대성당 |
| `zh` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phổ Quang / Nhà thờ Quảng Ngãi | Phổ Quang寺 / Quảng Ngãi大教堂 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' và '大教堂' ở phần Địa điểm gần đây. | 普光寺 / 广义大教堂 |
