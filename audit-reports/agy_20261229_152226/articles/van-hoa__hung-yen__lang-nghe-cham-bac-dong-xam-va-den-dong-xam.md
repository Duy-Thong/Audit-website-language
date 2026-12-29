# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam`

- **Route:** `/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__lang-nghe-cham-bac-dong-xam-va-den-dong-xam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[6]` | những sản phẩm đồ thờ tự như đỉnh, hạc, bát hương | rituelle Gegenstände wie Vasen, Kraniche, Weihrauchgefäße | `cultural_term` | 'Đỉnh' (đỉnh đồng) bị dịch sai thành 'Vasen' (bình hoa). | rituelle Gegenstände wie dreibeinige Räuchergefäße, Kraniche, Weihrauchschalen |
| `fr` | 🟡 MEDIUM | `blocks[6]` | những sản phẩm đồ thờ tự như đỉnh, hạc, bát hương | des objets rituels tels que des vases, des grues, des brûle-parfums | `cultural_term` | 'Đỉnh' (đỉnh đồng / lư hương ba chân) bị dịch sai thành 'vases' (bình hoa). | des objets rituels tels que des brûle-parfums tripodes, des grues, des encensoirs |
| `ja` | 🟡 MEDIUM | `headings[11]` | Đền A Sào | アーサオ寺 | `cultural_term` | 'Đền' là đền/miếu thờ thần/danh nhân (nên dùng 祠/廟), nhưng bị dịch thành '寺' (chùa Phật giáo). Lỗi tương tự ở blocks[18]. | アーサオ祠 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Nằm bên dòng sông Vông, Đền Đồng Xâm là ngôi đền cổ có quy mô lớn | 同沁祠坐落于云江畔，是一座规模宏大的古祠 | `proper_noun` | Tên địa danh 'sông Vông' bị dịch sai thành '云江' (Vân Giang). | 同沁祠坐落于Vông江畔，是一座规模宏大的古祠 |
| `en` | 🔵 LOW | `blocks[5]` | hệ thống kiến trúc truyền thống đặc sắc với nghi môn, tiền tế, trung tế và hậu cung | traditional architectural system with the nghi mon, tien te, trung te, and hau cung | `untranslated_term` | Các thuật ngữ kiến trúc tiếng Việt (nghi môn, tiền tế, trung tế, hậu cung) để nguyên không dịch hoặc không chú thích nghĩa tiếng Anh. | traditional architectural system with the ceremonial gate, front hall, middle hall, and rear sanctuary |
