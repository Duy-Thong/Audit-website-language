# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-vinh-trang`

- **Route:** `/van-hoa/dong-thap/chua-vinh-trang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-vinh-trang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-vinh-trang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-vinh-trang | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | phường Mỹ Phong, tỉnh Đồng Tháp | 동탑성 미퐁坊 | `mixed_script` | Chèn chữ Hán (`坊`) trực tiếp vào giữa câu tiếng Hàn thay vì dùng chữ Hangul. | Sửa thành `동탑성 미퐁 방` hoặc `동탑성 미퐁 동`. |
| `es` | 🔵 LOW | `blocks[10]` | bộ tượng Tam Tôn cổ bằng đồng | el conjunto de estatuas Tam Ton de bronce | `untranslated_term` | Để sót từ tiếng Việt `Tam Ton` không dịch hoặc giải thích trong câu tiếng Tây Ban Nha. | Dịch thành `las estatuas de los Tres Venerables (Tam Tôn)`. |
