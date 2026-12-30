# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/hoang-thanh-thang-long`

- **Route:** `/van-hoa/ha-noi/hoang-thanh-thang-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/hoang-thanh-thang-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__hoang-thanh-thang-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/hoang-thanh-thang-long | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | từ thời Đại La (thế kỷ VII–IX) | 다이로 시대(7~9세기)에 | `wrong_name` | Sai tên thời kỳ/địa danh 'Đại La' bị phiên âm thành '다이로' (như Đại Lộ) thay vì '다이라'. | 다이라 시대(7~9세기)에 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Cột cờ Hà Nội | 하노이 기둥 | `mistranslation` | Dịch sai nghĩa: '하노이 기둥' nghĩa là 'cột/trụ Hà Nội', bỏ sót yếu tố 'cờ' (Cột cờ). | 하노이 깃대 |
| `ko` | 🔵 LOW | `title` | Hoàng thành Thăng Long - Hà Nội \| Deep Culture | 탕롱 황성 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
