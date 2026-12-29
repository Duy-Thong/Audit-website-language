# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lang-nghe-bat-trang`

- **Route:** `/van-hoa/lang-nghe-bat-trang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lang-nghe-bat-trang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lang-nghe-bat-trang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lang-nghe-bat-trang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lang-nghe-bat-trang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lang-nghe-bat-trang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lang-nghe-bat-trang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lang-nghe-bat-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lang-nghe-bat-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lang-nghe-bat-trang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `title, h1, blocks[4..22]` | Bát Tràng | h1: 밧짱 / blocks[4..19]: 바트짱 / blocks[20,22]: 박짱 | `inconsistent_terminology` | Phiên âm địa danh 'Bát Tràng' không nhất quán trong cùng một bài viết với 3 cách viết khác nhau (밧짱, 바트짱, 박짱). | Thống nhất dùng một cách phiên âm chuẩn (ví dụ '밧짱'). |
| `zh` | 🟡 MEDIUM | `description, headings[1..4], blocks[4..19]` | Bát Tràng; Bồ Bát | Bat Trang 陶瓷...; 来自 Bồ Bát 地区 | `untranslated_fragment` | Chữ Latin 'Bat Trang' và chữ Việt có dấu 'Bồ Bát' bị sót giữa câu tiếng Trung, trong khi title/h1 và blocks[20,22] lại dùng '八场'. | Thống nhất dịch thành '八场' và '蒲拔' (Bồ Bát). |
| `zh` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Nghề gốm Bát Tràng | 八场村 | `mistranslation` | Dịch 'Nghề gốm Bát Tràng' thành '八场村' (Làng Bát Tràng), bỏ sót hoàn toàn nghĩa 'nghề gốm'. | Đổi thành '八场制陶工艺' hoặc '八场陶瓷工艺'. |
| `en` | 🔵 LOW | `title, h1, headings[0], blocks[2]` | Nghề gốm Bát Tràng | Bat Trang Craft Village | `mistranslation` | Dịch 'Nghề gốm Bát Tràng' thành 'Bat Trang Craft Village' (Làng nghề Bát Tràng), làm mất yếu tố 'gốm' (pottery/ceramics). | Đổi thành 'Bat Trang Pottery Craft' hoặc 'Bat Trang Ceramics Craft'. |
| `ja` | 🔵 LOW | `title, h1, headings[0], blocks[2]` | Nghề gốm Bát Tràng | バッチャン工芸村 | `mistranslation` | Dịch 'Nghề gốm Bát Tràng' thành 'バッチャン工芸村' (Làng nghề Bát Tràng), thiếu yếu tố 'gốm' (陶芸/焼き物). | Đổi thành 'バッチャン陶芸' hoặc 'バッチャン焼の伝統工芸'. |
