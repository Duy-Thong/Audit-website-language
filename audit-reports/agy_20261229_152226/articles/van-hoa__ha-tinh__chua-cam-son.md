# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-cam-son`

- **Route:** `/van-hoa/ha-tinh/chua-cam-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-cam-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-cam-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-cam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-cam-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-cam-son | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-cam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-cam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-cam-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-cam-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title, description, h1, headings[0], headings[2], blocks[2], blocks[4], blocks[5], blocks[7], blocks[10], blocks[12]` | Chùa Cảm Sơn / núi Nài (Cảm Sơn) | 感応寺 / ナイ山（感応山） | `wrong_proper_name` | Dịch sai tên 'Cảm Sơn' (感山) thành '感応' (Cảm Ứng). **→ Gợi ý:** Đổi '感応寺', '感応山' thành '感山寺', '感山'. |
| `ko` | 🟠 HIGH | `headings[11], blocks[17]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Dịch sai 'Chùa' thành '사오' (sao) trong '사오 찌에우선'. **→ Gợi ý:** Đổi thành '찌에우선 사찰'. |
| `ko` | 🟠 HIGH | `title, description, h1, headings[0], headings[2], blocks[2], blocks[4], blocks[5], blocks[7], blocks[10], blocks[12]` | Chùa Cảm Sơn | 참선사 | `wrong_proper_name` | Phiên âm sai tên 'Cảm Sơn' thành '참선사' ('Cảm' phải là '감', không phải '참'). **→ Gợi ý:** Đổi thành '감선사'. |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[16]` | Chùa Phổ Độ | 포득사 | `wrong_proper_name` | Phiên âm sai 'Phổ Độ' thành '포득사' (nhầm âm 'Độ' thành 'Đức'). **→ Gợi ý:** Đổi thành '포도사'. |
