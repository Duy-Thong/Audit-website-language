# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-tinh-nghiem`

- **Route:** `/van-hoa/dong-nai/chua-tinh-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-tinh-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-tinh-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-tinh-nghiem | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-tinh-nghiem | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-tinh-nghiem | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1` | Chùa Tịnh Nghiêm | 뚜이응이엠 사찰 | `wrong_name` | Phiên âm sai tên chùa: "Tịnh" bị phiên âm thành "뚜이" (giống Tuy/Tùy) thay vì "띤" hoặc Hán-Hàn "정엄사". **→ Gợi ý:** 띤응이엠 사찰 (hoặc 정엄사) |
| `ja` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** ヴィエンザック寺 / ダイフオック寺 |
| `ko` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác 사찰 / Đại Phước 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. **→ Gợi ý:** 비엔자크 사원 / 다이프억 사원 |
| `zh` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. **→ Gợi ý:** 圆觉寺 / 大福寺 |
