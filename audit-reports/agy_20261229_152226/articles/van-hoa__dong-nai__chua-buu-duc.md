# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-buu-duc`

- **Route:** `/van-hoa/dong-nai/chua-buu-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-buu-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-buu-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-buu-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-buu-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-buu-duc | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-buu-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-buu-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-buu-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-buu-duc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[11]` | Chùa Bửu Đức được Đại đức Thích Pháp Bửu khai sơn vào năm 1970. | 부득사는 1970년 틱 팝 부득 대덕이 개산하였습니다. | `wrong_name` | Dịch sai tên nhân vật: 'Thích Pháp Bửu' bị dịch thành '틱 팝 부득' (Thích Pháp Bửu Đức), nhầm với tên chùa Bửu Đức. | 틱 팝 브우 대덕 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm trên đường Huỳnh Văn Nghệ, phường Trấn Biên, tỉnh Đồng Nai. | 동나이성 쩐비엔坊 후인반응에 거리에 위치합니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào từ tiếng Hàn (쩐비엔坊) thay vì dịch hoặc phiên âm thống nhất sang Hangul. | 쩐비엔 프엉 |
| `ja` | 🔵 LOW | `title` | Chùa Bửu Đức - Đồng Nai \| Deep Culture | ブー・ドゥック寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Bửu Đức - Đồng Nai \| Deep Culture | 부득사 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
