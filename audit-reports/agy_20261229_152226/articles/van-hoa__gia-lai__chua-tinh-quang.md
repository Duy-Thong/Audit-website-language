# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-tinh-quang`

- **Route:** `/van-hoa/gia-lai/chua-tinh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-tinh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-tinh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-tinh-quang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-tinh-quang | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0,2,3], blocks[2,4,5,7,11]` | Chùa Tịnh Quang | 뚜이프억 사원 | `wrong_name` | Toàn bộ bài viết dịch sai tên 'Chùa Tịnh Quang' thành '뚜이프억 사원' (Chùa Tuy Phước). | Sửa tất cả thành '띤꽝 사원' hoặc '정광사'. |
| `ja` | 🔵 LOW | `title` | Chùa Tịnh Quang - Gia Lai \| Deep Culture | ティンクアン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Tịnh Quang - Gia Lai \| Deep Culture | 뚜이프억 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
