# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-kim-lien`

- **Route:** `/van-hoa/ha-noi/den-kim-lien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-kim-lien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-kim-lien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[11], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `en` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | Hoan Kiem Lake - Ngoc Son Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='Hoan Kiem Lake - Ngoc Son Temple' \| Chuẩn H1='Ho Guom - Ngoc Son Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `headings[11], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | ホアンキエム湖・玉山祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='ホアンキエム湖・玉山祠' \| Chuẩn H1='ホアンキエム湖 - 玉山祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) dù phía sau đã dịch là '広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | クアンスー寺 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 호안끼엠 호수·응옥썬 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='호안끼엠 호수·응옥썬 사당' \| Chuẩn H1='호안끼엠 호수 - 응옥선 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Hệ thống cửa võng, hoành phi, câu đối, ngai thờ và đồ thờ cổ | 운문, 편액, 주련, 신좌, 고대 제기 등은 | `mistranslation` | 'cửa võng' (kiến trúc gỗ chạm khắc treo trước bàn thờ) bị dịch nhầm thành '운문' (họa tiết mây). | 끄어봉(장식 문틀), 편액, 주련, 신좌, 고대 제기 등은 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hangul (사찰). | 꽌스 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 还剑湖·玉山祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='还剑湖·玉山祠' \| Chuẩn H1='还剑湖 - 玉山祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | 馆使寺 |
| `de` | 🔵 LOW | `blocks[9]` | được xếp hạng Di tích quốc gia đặc biệt | als nationales Sondendenkmal eingestuft wurde. | `typo` | Lỗi chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r'). | als nationales Sonderdenkmal eingestuft wurde. |
| `ko` | 🔵 LOW | `title` | Đền Kim Liên - Hà Nội \| Deep Culture | 낌리엔 사당 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
