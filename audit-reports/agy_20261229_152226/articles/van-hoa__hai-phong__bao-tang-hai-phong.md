# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/bao-tang-hai-phong`

- **Route:** `/van-hoa/hai-phong/bao-tang-hai-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/bao-tang-hai-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__bao-tang-hai-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/bao-tang-hai-phong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/bao-tang-hai-phong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[13]` | Đây là một trong những điểm đến văn hóa, lịch sử đáng chú ý | ここは、港湾都市について学ぶ際に観光客にとって注目すべき文化・歴史的 destinations の一つです。 | `untranslated_word` | Sót từ tiếng Anh 'destinations' chưa dịch trong câu tiếng Nhật. | ここは、港湾都市について学ぶ際に観光客にとって注目すべき文化・歴史的観光地の一つです。 |
| `ko` | 🔵 LOW | `title` | Bảo tàng Hải Phòng - Hải Phòng \| Deep Culture | 하이퐁 박물관 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
