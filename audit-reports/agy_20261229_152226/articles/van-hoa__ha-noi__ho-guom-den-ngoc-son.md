# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/ho-guom-den-ngoc-son`

- **Route:** `/van-hoa/ha-noi/ho-guom-den-ngoc-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/ho-guom-den-ngoc-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__ho-guom-den-ngoc-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/ho-guom-den-ngoc-son | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `en` | 🟡 MEDIUM | `blocks[10]` | Đền Kim Liên | Kim Liên Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên Temple' \| Chuẩn H1='Kim Lien Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Kim Liên | Kim Liên祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên祠' \| Chuẩn H1='キムリエン祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sứ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Sứ' \| Thực tế='Quán Sứ寺' \| Chuẩn H1='クアンスー寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[18]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `leftover_vietnamese` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) ngay trước 'バーディン広場' gây lặp nghĩa. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Kim Liên | Kim Liên 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên 사당' \| Chuẩn H1='낌리엔 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Sứ' \| Thực tế='Quán Sứ 사찰' \| Chuẩn H1='꽌스 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[17]` | Chùa Một Cột | 못탑사 | `mistranslation` | Dịch sai và trộn từ Việt 'Một' thành '못탑사' (Chùa tháp Một) thay vì tên chuẩn của Chùa Một Cột. | 일주사 (한기둥 사원) |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Kim Liên | Kim Liên庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên庙' \| Chuẩn H1='金莲祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sứ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Chùa Quán Sứ | Quán Sứ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Sứ' \| Thực tế='Quán Sứ寺' \| Chuẩn H1='馆使寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Hồ Gươm (Hồ Hoàn Kiếm) là thắng cảnh và di tích lịch sử – văn hóa đặc biệt gắn liền với quá trình hình thành, phát triển | 还剑湖（Hoàn Kiếm湖）是与升龙—河内形成和发展过程紧密相连的特殊历史文化遗迹和名胜。湖泊位于首都中心，是典型的景观、文化和信仰空间，同时与15世纪黎利王击败明军后将宝剑归还神龟的传说相关联。这一传说形成了“还剑湖”之名，成为和平、独 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiếm湖）是与升龙—河内形成和发展过程紧密相连的特殊历史文化遗迹和名胜。湖泊位于首都中心，是典型的景观、文化和信仰空间，同时与15世纪黎利王击败明军后将宝剑归还神龟的传说相关联。这一传说形成了“还剑湖”之名，成为和平、独立和民族主权愿望的象征。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `es` | 🔵 LOW | `blocks[4]` | Hồ Gươm (Hồ Hoàn Kiếm) | El Lago Hoan Kiem (Lago Hoan Kiem) | `mistranslation` | Cả 'Hồ Gươm' và 'Hồ Hoàn Kiếm' đều dịch thành 'Lago Hoan Kiem', gây lặp vô nghĩa. | El Lago Ho Guom (Lago Hoan Kiem) |
| `ko` | 🔵 LOW | `title` | Hồ Gươm - Đền Ngọc Sơn - Hà Nội \| Deep Culture | 호안끼엠 호수 - 응옥선 사당 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
