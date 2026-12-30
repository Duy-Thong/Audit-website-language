# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/dinh-huong-canh`

- **Route:** `/van-hoa/phu-tho/dinh-huong-canh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/dinh-huong-canh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__dinh-huong-canh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/dinh-huong-canh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/dinh-huong-canh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/dinh-huong-canh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description, blocks[5]` | vua Ngô Xương Ngập, vua Ngô Xương Văn | 吴权帝、吴昌文帝 | `wrong_person_name` | Dịch nhầm tên nhân vật lịch sử: vua Ngô Xương Ngập (吴昌岌) bị đổi thành Ngô Quyền (吴权帝 - cha của Ngô Xương Ngập). | 吴昌岌帝、吴昌文帝 |
| `ja` | 🟡 MEDIUM | `blocks[7]` | các hiệp thợ ngoã Hương Canh | フオンカインの陶工組合 | `mistranslation` | 'thợ ngoã' là thợ lợp ngói/thợ nề (瓦職人), bị dịch nhầm thành '陶工' (thợ gốm). | フオンカインの瓦職人組合 |
| `ko` | 🟡 MEDIUM | `description` | thế kỷ XVII – XVIII | 1718세기 | `typo` | Thiếu dấu gạch nối/ngã giữa 17 và 18 thành 'thế kỷ 1718'. | 17~18세기 |
