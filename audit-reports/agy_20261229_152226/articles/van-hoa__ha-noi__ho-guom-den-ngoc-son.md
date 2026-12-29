# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/ho-guom-den-ngoc-son`

- **Route:** `/van-hoa/ha-noi/ho-guom-den-ngoc-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/ho-guom-den-ngoc-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__ho-guom-den-ngoc-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. **→ Gợi ý:** Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. **→ Gợi ý:** Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) ngay trước 'バーディン広場' gây lặp nghĩa. **→ Gợi ý:** バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[17]` | Chùa Một Cột | 못탑사 | `mistranslation` | Dịch sai và trộn từ Việt 'Một' thành '못탑사' (Chùa tháp Một) thay vì tên chuẩn của Chùa Một Cột. **→ Gợi ý:** 일주사 (한기둥 사원) |
| `es` | 🔵 LOW | `blocks[4]` | Hồ Gươm (Hồ Hoàn Kiếm) | El Lago Hoan Kiem (Lago Hoan Kiem) | `mistranslation` | Cả 'Hồ Gươm' và 'Hồ Hoàn Kiếm' đều dịch thành 'Lago Hoan Kiem', gây lặp vô nghĩa. **→ Gợi ý:** El Lago Ho Guom (Lago Hoan Kiem) |
