# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/van-mieu-tran-bien`

- **Route:** `/van-hoa/dong-nai/van-mieu-tran-bien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/van-mieu-tran-bien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__van-mieu-tran-bien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/van-mieu-tran-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/van-mieu-tran-bien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/van-mieu-tran-bien | 🔵 LOW | 2 | 0 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/van-mieu-tran-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/van-mieu-tran-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/van-mieu-tran-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/van-mieu-tran-bien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🔵 LOW | `title` | Văn Miếu Trấn Biên - Đồng Nai \| Deep Culture | ヴァン・ミエウ・チャン・ビエン - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `description` | Văn Miếu Trấn Biên là văn miếu đầu tiên được xây dựng tại xứ Đàng Trong vào năm 1715. | 짜안비엔 문묘는 1715년 당쯔엉(내륙) 지역에 처음 세워진 문묘입니다. | `cultural_term` | 'xứ Đàng Trong' (vùng lãnh thổ chúa Nguyễn phía Nam) bị chú thích nhầm thành '내륙' (nội địa/đất liền). | Sửa thành '당쯔엉(남부 지역)' hoặc bỏ chú thích '(내륙)'. |
| `ko` | 🔵 LOW | `title` | Văn Miếu Trấn Biên - Đồng Nai \| Deep Culture | 짜안비엔 문묘 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
