# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-mau`

- **Route:** `/van-hoa/hung-yen/den-mau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-mau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-mau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-mau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-mau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-mau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[8]` | làm lễ mộc dục rất độc đáo | para la ceremonia de mộc dục | `untranslated_text` | Vietnamese ritual term 'mộc dục' (ritual bathing) is left untranslated in Spanish without explanation. | para la ceremonia de baño ritual (mộc dục) |
| `fr` | 🟡 MEDIUM | `blocks[7]` | chiếc kiệu Bát Cống tinh xảo | la palanquin Bát Cống raffinée | `grammar_error` | 'palanquin' is masculine in French, so 'la ... raffinée' is grammatically incorrect. | le palanquin Bát Cống raffiné |
| `ja` | 🟡 MEDIUM | `blocks[4]` | của tỉnh Hưng Yên | ハンイエン省で | `place_name_mistranslation` | Typo in province name: 'ハンイエン省' instead of 'フンイエン省' (Hưng Yên). | フンイエン省で |
