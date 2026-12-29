# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-kim-lien`

- **Route:** `/van-hoa/ha-noi/den-kim-lien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-kim-lien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-kim-lien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-kim-lien | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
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
| `ja` | 🟡 MEDIUM | `blocks[9]` | Trong hệ thống di sản của Hà Nội, Đền Kim Liên giữ vị trí đặc biệt bởi đây là trấn phía Nam của Thăng Long Tứ Trấn, cùng | ハノイの遺産システムにおいて、キムリエン祠は特別な位置を占めています。なぜなら、ここはタンロン四鎮の南の鎮であり、バクマー祠、ヴォイフック祠、クアンタイン祠とともに、伝統的な概念に従ってタンロン王城の四方を守る神聖な祠のシステムを形成してい | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (ハノイの遺産システムにおいて、キムリエン祠は特別な位置を占めています。なぜなら、ここはタンロン四鎮の南の鎮であり、バクマー祠、ヴォイフック祠、クアンタイン祠とともに、伝統的な概念に従ってタンロン王城の四方を守る神聖な祠のシステムを形成しているからです。この遺跡の歴史的、建築的、信仰的価値は、タンロン四鎮の一部としてキムリエン祠が政府首相の2022年1月18日付決定第93/QĐ-T... | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[21]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) dù phía sau đã dịch là '広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | クアンスー寺 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 호안끼엠 호수·응옥썬 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='호안끼엠 호수·응옥썬 사당' \| Chuẩn H1='호안끼엠 호수 - 응옥선 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Hệ thống cửa võng, hoành phi, câu đối, ngai thờ và đồ thờ cổ | 운문, 편액, 주련, 신좌, 고대 제기 등은 | `mistranslation` | 'cửa võng' (kiến trúc gỗ chạm khắc treo trước bàn thờ) bị dịch nhầm thành '운문' (họa tiết mây). | 끄어봉(장식 문틀), 편액, 주련, 신좌, 고대 제기 등은 |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Trong hệ thống di sản của Hà Nội, Đền Kim Liên giữ vị trí đặc biệt bởi đây là trấn phía Nam của Thăng Long Tứ Trấn, cùng | 하노이 유산 체계에서 낌리엔 사당은 탕롱 사진의 남쪽 진을 담당하고 있어 특별한 위치를 차지합니다. 백마 사당, 보이푹 사당, 꽌타인 사당과 함께 전통 관념에 따라 탕롱 왕도의 사방을 보호하는 신성한 사당 체계를 형 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (제93/QĐ-TTg호에) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hangul (사찰). | 꽌스 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 还剑湖·玉山祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='还剑湖·玉山祠' \| Chuẩn H1='还剑湖 - 玉山祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Trong hệ thống di sản của Hà Nội, Đền Kim Liên giữ vị trí đặc biệt bởi đây là trấn phía Nam của Thăng Long Tứ Trấn, cùng | 在河内的遗产体系中，金莲祠占有特殊地位，因为它是升龙四镇的南方镇守祠，与白马祠、伏象祠和真武祠共同构成了按照传统观念保护升龙京城四方的神圣祠庙体系。该遗迹的历史、建筑和信仰价值已获得国家认可，升龙四镇（包括金莲祠）根据政府总理2022年1月 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (在河内的遗产体系中，金莲祠占有特殊地位，因为它是升龙四镇的南方镇守祠，与白马祠、伏象祠和真武祠共同构成了按照传统观念保护升龙京城四方的神圣祠庙体系。该遗迹的历史、建筑和信仰价值已获得国家认可，升龙四镇（包括金莲祠）根据政府总理2022年1月18日第93/QĐ-TTg号决定被列为国家特别遗迹。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[16]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | 馆使寺 |
| `de` | 🔵 LOW | `blocks[9]` | được xếp hạng Di tích quốc gia đặc biệt | als nationales Sondendenkmal eingestuft wurde. | `typo` | Lỗi chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r'). | als nationales Sonderdenkmal eingestuft wurde. |
| `ko` | 🔵 LOW | `title` | Đền Kim Liên - Hà Nội \| Deep Culture | 낌리엔 사당 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
