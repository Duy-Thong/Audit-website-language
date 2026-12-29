# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-bach-ma`

- **Route:** `/van-hoa/ha-noi/den-bach-ma`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-bach-ma
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-bach-ma.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-bach-ma | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-bach-ma | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. **→ Gợi ý:** Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. **→ Gợi ý:** Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺) thay vì phiên âm katakana nhất quán. **→ Gợi ý:** クアンスー寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) dù phía sau đã dịch là '広場'. **→ Gợi ý:** バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hangul (사찰). **→ Gợi ý:** 꽌스 사찰 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). **→ Gợi ý:** 馆使寺 |
