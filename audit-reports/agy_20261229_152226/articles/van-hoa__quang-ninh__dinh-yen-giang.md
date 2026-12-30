# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/dinh-yen-giang`

- **Route:** `/van-hoa/quang-ninh/dinh-yen-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/dinh-yen-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__dinh-yen-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/dinh-yen-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/dinh-yen-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/dinh-yen-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/dinh-yen-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/dinh-yen-giang | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description, blocks[5], blocks[7], blocks[9..11], headings[4]` | Đình Yên Giang | Die Yên Giang-Gemeinschaftshaus | `grammar_gender_error` | Danh từ 'Gemeinschaftshaus' trong tiếng Đức là giống trung (das Haus), dùng mạo từ 'Die' (hoặc 'der' ở headings[4]) là sai ngữ pháp. | Das Yên Giang-Gemeinschaftshaus / des Yên Giang-Gemeinschaftshauses |
| `fr` | 🟡 MEDIUM | `description, blocks[5], blocks[7], blocks[10], blocks[11]` | Đình Yên Giang | Le Maison communale Yên Giang | `grammar_gender_error` | Danh từ 'maison' trong tiếng Pháp là giống cái (féminin), dùng mạo từ 'Le' là sai ngữ pháp. | La Maison communale Yên Giang |
| `es` | 🔵 LOW | `blocks[5]` | tọa lạc tại phường Quảng Yên, tỉnh Quảng Ninh | se encuentra en Phường Quảng Yên, provincia de Quảng Ninh | `leftover_vietnamese_word` | Sót từ tiếng Việt 'Phường' chưa dịch sang tiếng Tây Ban Nha. | se encuentra en el barrio Quảng Yên, provincia de Quảng Ninh |
