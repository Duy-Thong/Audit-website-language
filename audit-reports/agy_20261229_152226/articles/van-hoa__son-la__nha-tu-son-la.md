# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/nha-tu-son-la`

- **Route:** `/van-hoa/son-la/nha-tu-son-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/nha-tu-son-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__nha-tu-son-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/nha-tu-son-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/nha-tu-son-la | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/nha-tu-son-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/nha-tu-son-la | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La博物館 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (博物館). | ソンラ博物館 |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Nghĩa địa Gốc Ổi | 고이 응에아 묘지 | `proper_name` | Phiên âm sai địa danh 'Gốc Ổi' thành '고이 응에아' (nhầm lẫn từ 'Nghĩa' trong 'Nghĩa địa'). | 곡오이(Gốc Ổi) 묘지 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La 박물관 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (박물관). | 선라 박물관 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Sơn La | Sơn La博物馆 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (博物馆). | 山罗博物馆 |
