# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-quan-su`

- **Route:** `/van-hoa/ha-noi/chua-quan-su`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-quan-su
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-quan-su.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-quan-su | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-quan-su | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-quan-su | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | tọa lạc tại số 73 phố Quán Sứ, phường Cửa Nam, thành phố Hà Nội. | 하노이시 꾸아남坊 꽌스 거리 73번지에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán "坊" trực tiếp vào giữa câu tiếng Hàn. **→ Gợi ý:** 하노이시 꾸아남동 꽌스 거리 73번지에 자리하고 있습니다. |
| `de` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) chưa dịch sang "Platz". **→ Gợi ý:** Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) chưa dịch sang "Place". **→ Gợi ý:** Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) dù đã dịch "広場". **→ Gợi ý:** バーディン広場 - 主席府 - ホー・チ・ミン廟 |
