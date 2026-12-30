# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-vinh-ninh`

- **Route:** `/van-hoa/phu-tho/chua-vinh-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-vinh-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-vinh-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-vinh-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-vinh-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-vinh-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-vinh-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-vinh-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-vinh-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-vinh-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[4] / blocks[14]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân Temple | `untranslated_word` | Sót chữ 'thờ' tiếng Việt viết thường ở đầu tên riêng tiếng Anh. | Sửa thành 'Quốc Tổ Lạc Long Quân Temple' (hoặc 'Lạc Long Quân National Ancestor Temple'). |
| `ja` | 🟡 MEDIUM | `headings[4..5] / blocks[14..15]` | Đền thờ Quốc Tổ Lạc Long Quân / Bảo tàng Hùng Vương | thờ Quốc Tổ Lạc Long Quân祠 / Hùng Vương博物館 | `mixed_script` | Trộn tiếng Việt có dấu (và sót chữ 'thờ') với chữ Hán (祠, 博物館) trong mục địa điểm gần đây. | Sửa thành '国祖ラック・ロン・クアン祠 / フン王博物館'. |
| `ko` | 🟡 MEDIUM | `headings[4..5] / blocks[14..15]` | Đền thờ Quốc Tổ Lạc Long Quân / Bảo tàng Hùng Vương | thờ Quốc Tổ Lạc Long Quân 사당 / Hùng Vương 박물관 | `mixed_script` | Trộn tiếng Việt có dấu (và sót chữ 'thờ') với Hangul trong mục địa điểm gần đây. | Sửa thành '국조 락롱꾸언 사당 / 훙브엉 박물관'. |
| `zh` | 🟡 MEDIUM | `headings[4..5] / blocks[14..15]` | Đền thờ Quốc Tổ Lạc Long Quân / Bảo tàng Hùng Vương | thờ Quốc Tổ Lạc Long Quân庙 / Hùng Vương博物馆 | `mixed_script` | Trộn tiếng Việt có dấu (và sót chữ 'thờ') với chữ Hán (庙, 博物馆) trong mục địa điểm gần đây. | Sửa thành '国祖貉龙君庙 / 雄王博物馆'. |
