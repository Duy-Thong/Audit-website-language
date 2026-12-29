# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-quan-su`

- **Route:** `/van-hoa/ha-noi/chua-quan-su`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-quan-su
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-quan-su.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-quan-su | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-quan-su | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-quan-su | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-quan-su | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[12]` | Nhà thờ Lớn Hà Nội | St. Joseph's Cathedral, Hanoi | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='St. Joseph's Cathedral, Hanoi' \| Chuẩn H1='Hanoi Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | Hoan Kiem Lake - Ngoc Son Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='Hoan Kiem Lake - Ngoc Son Temple' \| Chuẩn H1='Ho Guom - Ngoc Son Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | ホアンキエム湖・玉山祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='ホアンキエム湖・玉山祠' \| Chuẩn H1='ホアンキエム湖 - 玉山祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Nhà thờ Lớn Hà Nội | 성 요셉 성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='성 요셉 성당' \| Chuẩn H1='하노이 대성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 호안끼엠 호수·응옥썬 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='호안끼엠 호수·응옥썬 사당' \| Chuẩn H1='호안끼엠 호수 - 응옥선 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | tọa lạc tại số 73 phố Quán Sứ, phường Cửa Nam, thành phố Hà Nội. | 하노이시 꾸아남坊 꽌스 거리 73번지에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán "坊" trực tiếp vào giữa câu tiếng Hàn. | 하노이시 꾸아남동 꽌스 거리 73번지에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Quán Sứ là một trong những ngôi chùa có vị trí đặc biệt quan trọng trong đời sống Phật giáo Việt Nam, tọa lạc tại s | 꽌스 사원은 베트남 불교 생활에서 특히 중요한 위치를 차지하는 사원 중 하나로, 하노이시 꾸아남坊 꽌스 거리 73번지에 자리하고 있습니다. 이 사원은 후 레 왕조 시기인 15세기경, 과거 '꽌스(Quán Sứ)'였던 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sứ)'였던) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Nhà thờ Lớn Hà Nội | 河内圣若瑟主教座堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='河内圣若瑟主教座堂' \| Chuẩn H1='河内大教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Hồ Gươm - Đền Ngọc Sơn | 还剑湖·玉山祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hồ Gươm - Đền Ngọc Sơn' \| Thực tế='还剑湖·玉山祠' \| Chuẩn H1='还剑湖 - 玉山祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `de` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) chưa dịch sang "Platz". | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `fr` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) chưa dịch sang "Place". | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🔵 LOW | `headings[11], blocks[20]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_word` | Sót chữ viết tắt tiếng Việt "QT" (Quảng trường) dù đã dịch "広場". | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🔵 LOW | `title` | Chùa Quán Sứ - Hà Nội \| Deep Culture | 꽌스 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
