# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-trieu-son`

- **Route:** `/van-hoa/ha-tinh/chua-trieu-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-trieu-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-trieu-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-trieu-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-trieu-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[12]` | Chùa Kim Quang | 金光学寺 | `wrong_proper_noun` | Dư chữ Hán '学' trong tên 'Chùa Kim Quang' (xuất hiện ở headings[12] và blocks[21]). **→ Gợi ý:** Sửa thành '金光寺'. |
| `ko` | 🟡 MEDIUM | `title` | Chùa Triệu Sơn - Hà Tĩnh \| Deep Culture | 사오 찌에우선 - 하띤 \| Deep Culture | `mistranslation` | Từ 'Chùa' bị dịch sai thành '사오' ở title, h1, headings[0] và blocks[2]. **→ Gợi ý:** Sửa thành '찌에우선 사원'. |
