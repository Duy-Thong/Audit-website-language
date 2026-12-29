# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-duc-duc`

- **Route:** `/van-hoa/hue/lang-duc-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-duc-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-duc-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-duc-duc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-duc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-duc-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-duc-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-duc-duc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[6], blocks[10], blocks[12]` | xây điện Long Ân... khu tẩm điện... | construir el điện Long Ân... el área del tẩm điện... | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'điện' và 'tẩm điện' trong câu tiếng Tây Ban Nha. | el palacio Long Ân / el área de los santuarios |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[19]` | tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにある | `wrong_name` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (dư âm 'ルアン' ở chữ Mai). | マイ・トゥック・ロアン通りにある |
| `de` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái und Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Huế entdecken (hoặc bỏ cụm từ thừa) |
| `en` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái, and Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Explore Hue (hoặc bỏ cụm từ thừa) |
| `es` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái y Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Explorar Huế (hoặc bỏ cụm từ thừa) |
| `fr` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | Dục Đức, Thành Thái et Duy Tân. Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | Découvrir Hué (hoặc bỏ cụm từ thừa) |
| `ja` | 🔵 LOW | `blocks[4]` | Dục Đức, Thành Thái và Duy Tân. Khám Phá Huế | 育徳帝、成泰帝、維新帝という三世代の皇帝にまつわる物語で印象的です。Khám Phá Huế | `leftover_vietnamese` | Cụm từ tiếng Việt 'Khám Phá Huế' ở cuối đoạn bị sót chưa dịch. | フエを探検 (hoặc bỏ cụm từ thừa) |
