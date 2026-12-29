# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/van-mieu-xich-dang`

- **Route:** `/van-hoa/hung-yen/van-mieu-xich-dang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/van-mieu-xich-dang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__van-mieu-xich-dang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/van-mieu-xich-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/van-mieu-xich-dang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/van-mieu-xich-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/van-mieu-xich-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/van-mieu-xich-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/van-mieu-xich-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/van-mieu-xich-dang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[6]` | mang đậm dáng dấp của Khuê Văn Các ở Hà Nội | que guarda gran parecido con el Khoe Van Cac de Hanói | `proper_noun` | Viết sai chính tả tên riêng 'Khuê Văn Các' thành 'Khoe Van Cac'. | que guarda gran parecido con el Khue Van Cac de Hanói |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền An Xá (Đền Đậu An) | アンサー寺（ダウアン寺） | `cultural_term` | 'Đền' bị dịch sai thành '寺' (chùa Phật giáo) thay vì '祠'/'廟'. Lỗi tương tự ở headings[10] ('ラインザン寺'), blocks[17], blocks[18]. | アンサー祠（ダウアン祠） |
