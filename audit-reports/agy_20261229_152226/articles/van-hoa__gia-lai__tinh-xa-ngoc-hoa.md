# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/tinh-xa-ngoc-hoa`

- **Route:** `/van-hoa/gia-lai/tinh-xa-ngoc-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/tinh-xa-ngoc-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__tinh-xa-ngoc-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/tinh-xa-ngoc-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🔵 LOW | `title` | Tịnh Xá Ngọc Hòa - Gia Lai \| Deep Culture | ティンサー・ゴックホア - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tịnh Xá Ngọc Hòa - Gia Lai \| Deep Culture | 정사 응옥호아 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5]` | quá trình phát triển của Hệ phái Khất sĩ | 与乞士派的發展历程 | `mixed_script` | Lẫn chữ Hán phồn thể '發展' trong văn bản tiếng Trung giản thể. | 与乞士派的发展历程 |
