# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/toa-thanh-tay-ninh`

- **Route:** `/van-hoa/tay-ninh/toa-thanh-tay-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/toa-thanh-tay-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__toa-thanh-tay-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings, blocks` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `CULTURAL_TERM` | Dịch xuyên suốt 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '떠이닌 성당' (nhà thờ Công giáo), gây hiểu nhầm nghiêm trọng về tôn giáo của công trình. | 떠이닌 성좌 |
| `fr` | 🔵 LOW | `blocks[10]` | Hai bên mặt tiền là lầu chuông và lầu trống | De part et d'autre de la façade se trouvent le clocher et le tambour | `MISTRANSLATION` | 'le tambour' nghĩa là cái trống, thiếu từ 'tour' (lầu trống). | De part et d'autre de la façade se trouvent le clocher et la tour du tambour |
