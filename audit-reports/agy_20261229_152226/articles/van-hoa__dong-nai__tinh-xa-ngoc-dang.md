# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/tinh-xa-ngoc-dang`

- **Route:** `/van-hoa/dong-nai/tinh-xa-ngoc-dang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/tinh-xa-ngoc-dang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__tinh-xa-ngoc-dang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[9]` | Tên gọi “tịnh xá” cũng là một dấu ấn quen thuộc của Hệ phái Khất sĩ. | El nombre “pagoda” es también una huella familiar de la Orden Khất sĩ. | `cultural_term` | Dịch thuật ngữ đặc trưng 'tịnh xá' thành từ chung 'pagoda' ngay trong câu giải thích nguồn gốc tên gọi 'tịnh xá' của Hệ phái Khất sĩ, làm sai lệch hoàn toàn ý nghĩa văn hóa. | El nombre “tịnh xá” es también una huella familiar de la Orden Khất sĩ. |
| `ko` | 🟡 MEDIUM | `description` | Khởi dựng từ thập niên 1930–1940 | 19301940년대에 세워졌으며 | `typo_number` | Thiếu dấu gạch nối/ngã giữa hai mốc năm 1930 và 1940, ghép liền thành '19301940'. | 1930~1940년대에 세워졌으며 |
| `ja` | 🔵 LOW | `title` | Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture | ティンサー・ゴックダン - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture | 정사 응옥당 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
