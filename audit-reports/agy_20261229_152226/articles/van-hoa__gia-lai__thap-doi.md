# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/thap-doi`

- **Route:** `/van-hoa/gia-lai/thap-doi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/thap-doi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__thap-doi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/thap-doi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/thap-doi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Quy Nhơn, tỉnh Gia Lai | 자라이성 꾸이년坊 | `mixed_script` | Lẫn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì viết Hangul '방'. **→ Gợi ý:** 자라이성 꾸이년방 |
| `ko` | 🔵 LOW | `headings[13], blocks[19]` | Chùa Ông Nhiêu | 오 니에우 사원 | `wrong_place_name` | Từ 'Ông' bị phiên âm sai thành '오' (Ô/O) thay vì '옹' (Ông). **→ Gợi ý:** 옹니에우 사원 |
