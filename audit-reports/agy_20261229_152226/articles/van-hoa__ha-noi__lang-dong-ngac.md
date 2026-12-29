# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-dong-ngac`

- **Route:** `/van-hoa/ha-noi/lang-dong-ngac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-dong-ngac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-dong-ngac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-dong-ngac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-dong-ngac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `en` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục Temple' \| Chuẩn H1='Voi Phuc Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục祠 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục祠) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục祠' \| Chuẩn H1='ヴォイフック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh祠' \| Chuẩn H1='クアンタイン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Hoàng thành Thăng Long | タンロン遺跡 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hoàng thành Thăng Long' \| Thực tế='タンロン遺跡' \| Chuẩn H1='タンロン皇城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[13]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trước 'バーディン広場' (đã có nghĩa là Quảng trường Ba Đình). | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục 사당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục 사당' \| Chuẩn H1='보이푹 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh 사당' \| Chuẩn H1='꽌타인 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục庙 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục庙) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục庙' \| Chuẩn H1='象伏祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh庙' \| Chuẩn H1='真武观' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Làng Đông Ngạc (còn gọi là làng Kẻ Vẽ) | 东鄂村（又称计画村） | `proper_noun_mistranslation` | Tên Nôm cổ 'Kẻ Vẽ' bị dịch nhầm theo âm/nghĩa Hán-Việt thành '计画村' (làng Kế hoạch), trong khi 'Kẻ' là tiếng Việt cổ chỉ làng/xóm. | 东鄂村（又称画村） |
| `ko` | 🔵 LOW | `title` | Làng Đông Ngạc - Hà Nội \| Deep Culture | 동낙 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
