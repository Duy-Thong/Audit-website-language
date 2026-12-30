# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/bao-tang-gia-lai`

- **Route:** `/van-hoa/gia-lai/bao-tang-gia-lai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/bao-tang-gia-lai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__bao-tang-gia-lai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/bao-tang-gia-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/bao-tang-gia-lai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/bao-tang-gia-lai | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/bao-tang-gia-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/bao-tang-gia-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/bao-tang-gia-lai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/bao-tang-gia-lai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Quy Nhơn, tỉnh Gia Lai | 자라이성 꾸이년坊 응우옌후에 거리 26번지에 위치하며 | `mixed_script` | Trộn chữ Hán (坊) vào giữa câu tiếng Hàn (Hán lẫn Hàn) khi dịch 'phường Quy Nhơn'. | Thay '꾸이년坊' bằng '꾸이년방' (hoặc '꾸이년동'). |
| `ja` | 🔵 LOW | `title` | Bảo tàng Gia Lai - Gia Lai \| Deep Culture | ザライ博物館 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Gia Lai - Gia Lai \| Deep Culture | 자라이 박물관 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
