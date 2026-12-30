# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-long`

- **Route:** `/van-hoa/dien-bien/ban-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-long | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-long | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🔵 LOW | `blocks[12]` | Bản Lồng được chính quyền nhân dân định hướng là điểm đến chiến lược của du lịch Điện Biên | バン・ロンは、2026年から2035年のディエンビエン観光の戦略的観光地として位置づけられ | `omission` | Bỏ sót chủ thể 'chính quyền nhân dân' (人民政府/地元当局) trong câu bị động. | バン・ロンは、地元当局によって2026年から2035年のディエンビエン観光の戦略的観光地として位置づけられ |
| `ja` | 🔵 LOW | `title` | Bản Lồng - Điện Biên \| Deep Culture | バン・ロン - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bản Lồng - Điện Biên \| Deep Culture | 반롱 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
