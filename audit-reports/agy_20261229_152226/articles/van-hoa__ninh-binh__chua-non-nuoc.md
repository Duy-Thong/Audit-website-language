# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-non-nuoc`

- **Route:** `/van-hoa/ninh-binh/chua-non-nuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-non-nuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-non-nuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-non-nuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-non-nuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-non-nuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-non-nuoc | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-non-nuoc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-non-nuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-non-nuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `description, blocks[4], blocks[5], blocks[6], blocks[8]` | Chùa Non Nước hiện tọa lạc... | Le pagode Non Nước est actuellement situé... | `grammar_error` | Sai giống danh từ tiếng Pháp: 'pagode' là giống cái ('la pagode ... située'), nhưng toàn bài dùng giống đực 'le pagode / du pagode'. | La pagode Non Nước est actuellement située... |
| `zh` | 🟠 HIGH | `description, blocks[4], blocks[6]` | hợp lưu của sông Đáy và sông Vân | 沱江与云江汇流处 | `proper_noun_error` | 'sông Đáy' (底江) bị dịch nhầm thành '沱江' (sông Đà). | 底江与云江汇流处 |
| `en` | 🟡 MEDIUM | `headings[4], blocks[11]` | Đền Thờ Trương Hán Siêu | Thờ Trương Hán Siêu Temple | `untranslated_term` | Sót động từ tiếng Việt 'Thờ' chưa dịch trong tên đền. | Truong Han Sieu Temple |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[11]` | Đền Thờ Trương Hán Siêu | Thờ Trương Hán Siêu祠 | `untranslated_term` | Sót động từ tiếng Việt 'Thờ' chưa dịch trong tên đền. | チュオン・ハン・シエウ祠 |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[11]` | Đền Thờ Trương Hán Siêu | Thờ Trương Hán Siêu 사당 | `untranslated_term` | Sót động từ tiếng Việt 'Thờ' chưa dịch trong tên đền. | 쯔엉한시에우 사당 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[11]` | Đền Thờ Trương Hán Siêu | Thờ Trương Hán Siêu庙 | `untranslated_term` | Sót động từ tiếng Việt 'Thờ' chưa dịch trong tên đền. | 张汉超祠 |
