# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-mau-son`

- **Route:** `/van-hoa/lao-cai/den-mau-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-mau-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-mau-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-mau-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-mau-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-mau-son | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-mau-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-mau-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[8]` | Nơi đây thờ Thánh Mẫu Liễu Hạnh | 这里供奉圣母女柳杏 | `WRONG_NAME` | Thừa chữ '女' trong tên '圣母女柳杏', cách viết chuẩn tiếng Trung là '圣母柳杏'. | 这里供奉圣母柳杏 |
| `ja` | 🔵 LOW | `headings[8]` | Đền Hàng Phố | Hàng Phố祠 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật ('Hàng Phố祠', lặp lại ở blocks[15]). | ハンフォー祠 |
| `zh` | 🔵 LOW | `headings[8]` | Đền Hàng Phố | Hàng Phố庙 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ('Hàng Phố庙', lặp lại ở blocks[15]). | 行街祠 |
