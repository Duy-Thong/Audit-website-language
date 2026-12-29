# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/chua-tan-bao`

- **Route:** `/van-hoa/lao-cai/chua-tan-bao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/chua-tan-bao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__chua-tan-bao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/chua-tan-bao | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/chua-tan-bao | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[5]` | Chùa Tân Bảo Lào Cai, còn được gọi là Chùa Lê Lợi... Ngôi chùa nằm ngay dưới chân núi Mai Lĩnh | Le pagode Tân Bảo Lào Cai, également appelé pagode Lê Lợi... Le pagode se trouve juste au pied de la montagne Mai Lĩnh | `grammar_error` | Dùng sai giống đực 'Le pagode / du pagode' xuyên suốt các đoạn blocks[5]–blocks[12] thay vì giống cái 'La pagode / de la pagode'. | La pagode Tân Bảo Lào Cai, également appelée pagode Lê Lợi... La pagode se trouve juste au pied... |
| `fr` | 🟡 MEDIUM | `description` | Chùa Tân Bảo, thường được gọi là Chùa Lê Lợi, là một cơ sở Phật giáo lâu đời | Le pagode Tân Bảo, communément appelé pagode Lê Lợi, est un établissement bouddhique ancien | `grammar_error` | Trong tiếng Pháp, danh từ 'pagode' mang giống cái (la pagode), nhưng bản dịch dùng giống đực (Le pagode, appelé). | La pagode Tân Bảo, communément appelée pagode Lê Lợi, est un établissement bouddhique ancien |
| `fr` | 🟡 MEDIUM | `headings[4]` | Kiến trúc và sinh hoạt văn hóa tại Chùa Tân Bảo | Architecture et vie culturelle au pagode Tân Bảo | `grammar_error` | Dùng sai mạo từ giống đực 'au pagode' thay vì giống cái 'à la pagode' (cũng lặp lại ở blocks[4] và blocks[10]). | Architecture et vie culturelle à la pagode Tân Bảo |
