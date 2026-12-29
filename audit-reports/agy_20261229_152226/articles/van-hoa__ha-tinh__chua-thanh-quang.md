# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-thanh-quang`

- **Route:** `/van-hoa/ha-tinh/chua-thanh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-thanh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-thanh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-thanh-quang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-thanh-quang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title` | Chùa Thanh Quang - Hà Tĩnh \| Deep Culture | タインヴァン寺 - ハティン省 \| Deep Culture | `wrong_proper_noun` | Tên 'Thanh Quang' bị dịch nhầm thành 'タインヴァン' (Thanh Vân/Văn) trong title, description, h1, headings và toàn bộ blocks. **→ Gợi ý:** Sửa thành 'タインクアン寺' (hoặc '清光寺') xuyên suốt bài. |
| `ko` | 🟡 MEDIUM | `headings[11]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Từ 'Chùa' bị dịch sai thành '사오' (trong cả headings[11] và blocks[20]). **→ Gợi ý:** Sửa thành '찌에우선 사원' hoặc '찌에우선 사찰'. |
| `ko` | 🟡 MEDIUM | `headings[12]` | Chùa Phổ Độ | 포득사 | `wrong_proper_noun` | 'Phổ Độ' bị phiên âm Hán-Hàn nhầm thành '포득' (Phổ Đức) trong headings[12] và blocks[21]. **→ Gợi ý:** Sửa thành '포도사' (보도사) hoặc '포도 사찰'. |
