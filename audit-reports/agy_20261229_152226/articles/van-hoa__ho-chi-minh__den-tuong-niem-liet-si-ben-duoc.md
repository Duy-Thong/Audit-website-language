# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc`

- **Route:** `/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__den-tuong-niem-liet-si-ben-duoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[7]` | được khởi công năm 1993 và khánh thành năm 1995 | a été inauguré en 1993 et achevé en 1995 | `mistranslation` | Dịch 'khởi công năm 1993' thành 'inauguré en 1993' (khánh thành năm 1993), gây mâu thuẫn với 'achevé en 1995'. **→ Gợi ý:** a été mis en chantier en 1993 et inauguré en 1995 |
| `ko` | 🟡 MEDIUM | `headings[14], blocks[21]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `cultural_term_error` | Dịch 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '떠이닌 성당' (nhà thờ Công giáo). **→ Gợi ý:** 떠이닌 성좌 |
| `zh` | 🟡 MEDIUM | `headings[13], blocks[20]` | Chùa Thiền Lâm (Chùa Gò Kén) | 禅林寺（高棉丘寺） | `wrong_place_name` | Dịch sai địa danh 'Gò Kén' thành '高棉' (Khmer/Cao Miên). **→ Gợi ý:** 禅林寺（鹅肯寺） |
