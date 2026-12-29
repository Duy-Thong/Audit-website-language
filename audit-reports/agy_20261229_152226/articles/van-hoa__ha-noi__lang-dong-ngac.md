# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-dong-ngac`

- **Route:** `/van-hoa/ha-noi/lang-dong-ngac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-dong-ngac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-dong-ngac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-dong-ngac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-dong-ngac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-dong-ngac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Đức. **→ Gợi ý:** Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Pháp. **→ Gợi ý:** Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trước 'バーディン広場' (đã có nghĩa là Quảng trường Ba Đình). **→ Gợi ý:** バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Làng Đông Ngạc (còn gọi là làng Kẻ Vẽ) | 东鄂村（又称计画村） | `proper_noun_mistranslation` | Tên Nôm cổ 'Kẻ Vẽ' bị dịch nhầm theo âm/nghĩa Hán-Việt thành '计画村' (làng Kế hoạch), trong khi 'Kẻ' là tiếng Việt cổ chỉ làng/xóm. **→ Gợi ý:** 东鄂村（又称画村） |
