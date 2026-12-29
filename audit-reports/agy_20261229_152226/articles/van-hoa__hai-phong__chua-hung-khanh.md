# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-hung-khanh`

- **Route:** `/van-hoa/hai-phong/chua-hung-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-hung-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-hung-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-hung-khanh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-hung-khanh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-hung-khanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | Chùa Hưng Khánh, còn được quen gọi là Chùa Trung Hành | 興慶寺は中和寺としても親しまれ | `wrong_proper_name` | Tên gọi 'Chùa Trung Hành' (中行) bị dịch sai Hán tự thành '中和寺' (Trung Hòa). **→ Gợi ý:** Đổi '中和寺' thành '中行寺' hoặc 'チュンハイン寺'. |
| `ko` | 🟠 HIGH | `headings[13],blocks[23]` | Chùa Dư Hàng | 즈하당 사원 | `wrong_proper_name` | Tên riêng 'Dư Hàng' bị phiên âm sai thành '즈하당' ở mục địa điểm gần đây. **→ Gợi ý:** Đổi thành '즈항 사원'. |
