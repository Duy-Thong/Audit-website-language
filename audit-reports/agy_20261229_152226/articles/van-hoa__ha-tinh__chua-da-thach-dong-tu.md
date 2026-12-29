# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-da-thach-dong-tu`

- **Route:** `/van-hoa/ha-tinh/chua-da-thach-dong-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-da-thach-dong-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-da-thach-dong-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-da-thach-dong-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings, blocks` | Chùa Đá (Thạch Động Tự) | 석굴사 (석동사) | `mistranslation` | Dịch sai "Chùa Đá" (Đá = stone/돌) thành "석굴사" (Chùa Hang/Động đá), gây nhầm lẫn với Chùa Hang. **→ Gợi ý:** 석사 (석동사) |
| `fr` | 🟡 MEDIUM | `blocks[7]` | làm nền đặt bàn thờ Phật. | qui aurait servi de base pour le autel du Bouddha. | `grammar_error` | Sai ngữ pháp tiếng Pháp: danh từ "autel" bắt đầu bằng nguyên âm nên phải dùng lược âm "l'autel", không dùng "le autel". **→ Gợi ý:** pour l'autel du Bouddha |
| `ja` | 🔵 LOW | `headings[8], blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đại Hùng") với chữ Hán ("寺"), không nhất quán với "大雄寺". **→ Gợi ý:** 大雄寺 |
| `zh` | 🔵 LOW | `headings[8], blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt ("Đại Hùng") với chữ Hán ("寺"), không nhất quán với "大雄寺". **→ Gợi ý:** 大雄寺 |
