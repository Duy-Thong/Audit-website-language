# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-thanh-luong`

- **Route:** `/van-hoa/ha-tinh/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[8]` | khánh thành Đại Hùng Bảo điện | le Grand Bouddha Hall (Đại Hùng Bảo điện) | `mixed_language` | Lẫn từ tiếng Anh 'Hall' trong câu tiếng Pháp. **→ Gợi ý:** Sửa thành 'la Grande Salle du Bouddha (Đại Hùng Bảo điện)'. |
| `es` | 🔵 LOW | `blocks[9]` | lầu chuông, lầu trống | el campanario, el tambor | `mistranslation` | Thiếu chữ 'torre del' cho 'lầu trống', chỉ dịch thành 'cái trống' (el tambor). **→ Gợi ý:** Sửa thành 'el campanario, la torre del tambor'. |
| `ja` | 🔵 LOW | `headings[12], blocks[22]` | Đền Chợ Củi | チョークイ寺 | `wrong_cultural_term` | Dùng '寺' (chùa) cho 'Đền' thay vì '廟' hoặc '祠'. **→ Gợi ý:** Sửa thành 'チョークイ祠' hoặc 'チョークイ廟'. |
| `ja` | 🔵 LOW | `headings[13], blocks[23]` | Đền Hồng Sơn | ホンソン寺 | `wrong_cultural_term` | Dùng '寺' (chùa) cho 'Đền' thay vì '廟' hoặc '祠'. **→ Gợi ý:** Sửa thành 'ホンソン廟' hoặc 'ホンソン祠'. |
| `zh` | 🔵 LOW | `headings[12], blocks[22]` | Đền Chợ Củi | 集市柴祠 | `mistranslation` | Dịch nghĩa đen từng từ tên riêng 'Chợ Củi' thành '集市柴' (chợ củi). **→ Gợi ý:** Giữ tên riêng 'Chợ Củi庙' hoặc phiên âm phù hợp. |
