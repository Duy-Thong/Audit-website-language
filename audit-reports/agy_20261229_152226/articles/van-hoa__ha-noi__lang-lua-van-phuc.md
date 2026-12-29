# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-lua-van-phuc`

- **Route:** `/van-hoa/ha-noi/lang-lua-van-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-lua-van-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-lua-van-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-lua-van-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-lua-van-phuc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[11], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `en` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục Temple' \| Chuẩn H1='Voi Phuc Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[11]` | Đền Kim Liên | Kim Liên Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên Temple' \| Chuẩn H1='Kim Lien Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `headings[11], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trong cụm tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục祠 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục祠) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục祠' \| Chuẩn H1='ヴォイフック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Đền Kim Liên | Kim Liên祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên祠' \| Chuẩn H1='キムリエン祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_fragment` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) trước 'バーディン広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục 사당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục 사당' \| Chuẩn H1='보이푹 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đền Kim Liên | Kim Liên 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên 사당' \| Chuẩn H1='낌리엔 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục庙 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phục庙) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đền Voi Phục | Voi Phục庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Voi Phục' \| Thực tế='Voi Phục庙' \| Chuẩn H1='象伏祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Đền Kim Liên | Kim Liên庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Kim Liên' \| Thực tế='Kim Liên庙' \| Chuẩn H1='金莲祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Làng lụa Vạn Phúc - Hà Nội \| Deep Culture | 반푹 비단 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
