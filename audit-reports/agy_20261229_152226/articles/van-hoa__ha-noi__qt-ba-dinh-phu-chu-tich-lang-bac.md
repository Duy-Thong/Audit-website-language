# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac`

- **Route:** `/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__qt-ba-dinh-phu-chu-tich-lang-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[13]` | Công trình được khởi công năm 1901 và hoàn thành năm 1906 | L'ouvrage a été inauguré en 1901 et achevé en 1906 | `mistranslation` | Dịch 'khởi công' (bắt đầu xây dựng) thành 'inauguré' (khánh thành) gây mâu thuẫn thời gian. | La construction de l'ouvrage a débuté en 1901 et s'est achevée en 1906 |
| `fr` | 🟠 HIGH | `blocks[9]` | Lăng được khởi công ngày 2/9/1973 và khánh thành ngày 29/8/1975. | Le Mausolée a été inauguré le 2 septembre 1973 et achevé le 29 août 1975. | `mistranslation` | Dịch 'khởi công' (bắt đầu xây dựng) thành 'inauguré' (khánh thành) làm sai lịch sử công trình. | Les travaux du Mausolée ont commencé le 2 septembre 1973 et il a été inauguré le 29 août 1975. |
| `de` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `es` | 🟡 MEDIUM | `blocks[4], blocks[8]` | khai sinh nước Việt Nam Dân chủ Cộng hòa | dando origen al Estado de Vietnam Democrático y Republicano | `historical_term` | Dịch tên quốc hiệu 'Việt Nam Dân chủ Cộng hòa' thành 'Estado de Vietnam Democrático y Republicano' không chuẩn. | dando origen a la República Democrática de Vietnam |
| `fr` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Hoàng thành Thăng Long | タンロン遺跡 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hoàng thành Thăng Long' \| Thực tế='タンロン遺跡' \| Chuẩn H1='タンロン皇城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[20]` | Đền Quán Thánh | Quán Thánh祠 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với Kanji (祠). | クアンタイン寺 |
| `ja` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường). | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Một Cột | 일주사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='일주사' \| Chuẩn H1='못탑사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[20]` | Đền Quán Thánh | Quán Thánh 사당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với Hangul (사당). | 꽌타인 사원 |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Một Cột | 一柱寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='一柱寺' \| Chuẩn H1='独柱寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[20]` | Đền Quán Thánh | Quán Thánh庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với chữ Hán (庙). | 真武观 |
| `ko` | 🔵 LOW | `title` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác - Hà Nội \| Deep Culture | 바딘광장 - 주석궁 - 호찌민 묘소 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
