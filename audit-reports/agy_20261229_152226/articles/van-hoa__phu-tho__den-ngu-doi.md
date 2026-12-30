# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-ngu-doi`

- **Route:** `/van-hoa/phu-tho/den-ngu-doi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-ngu-doi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-ngu-doi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-ngu-doi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-ngu-doi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-ngu-doi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | những lá cờ Tổ quốc, cờ thần, cờ hội | 태극기, 신기(神旗), 축제 깃발 | `mistranslation` | 'cờ Tổ quốc' (quốc kỳ Việt Nam) bị dịch sai nghiêm trọng thành '태극기' (Thái Cực Kỳ - quốc kỳ Hàn Quốc). | 국기, 신기(神旗), 축제 깃발 |
| `de` | 🟡 MEDIUM | `blocks[8]` | tế đốn | Tế đốn (Ritual des Baumstumpfes) | `mistranslation` | Chú thích sai nghĩa 'tế đốn' thành 'Ritual des Baumstumpfes' (nghi lễ gốc cây/khúc gỗ). | Tế đốn |
| `ko` | 🟡 MEDIUM | `description, blocks[4,5,10]` | đỉnh non Tản / núi Tản | 땀산 | `wrong_proper_name` | Núi Tản (Tản Viên) bị phiên âm sai thành '땀산' (Tam Sơn), đúng phải là '딴산'. | 딴산 |
