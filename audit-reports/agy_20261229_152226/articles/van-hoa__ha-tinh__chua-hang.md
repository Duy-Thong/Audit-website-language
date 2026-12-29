# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-hang`

- **Route:** `/van-hoa/ha-tinh/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-hang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-hang | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[11]` | lễ hội khai hạ đầu xuân | 下田节 | `mistranslation` | Dịch sai thuật ngữ văn hóa: "lễ hội khai hạ" bị dịch nhầm thành "下田节" (lễ hội xuống đồng). **→ Gợi ý:** 开贺节 |
| `zh` | 🟠 HIGH | `title, h1, headings, blocks` | Chùa Hang | 香寺 | `mistranslation` | Dịch sai hoàn toàn tên chùa: "Chùa Hang" (Hang = động đá) bị dịch thành "香寺" (Chùa Hương), gây nhầm lẫn. **→ Gợi ý:** 洞寺 |
| `ja` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Đá (Thạch Động Tự), Chùa Đại Hùng | Đá寺, Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). **→ Gợi ý:** 石寺（石洞寺）、大雄寺 |
| `zh` | 🔵 LOW | `headings[7..8], blocks[15..16]` | Chùa Đá (Thạch Động Tự), Chùa Đại Hùng | Đá寺, Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). **→ Gợi ý:** 石寺（石洞寺）、大雄寺 |
