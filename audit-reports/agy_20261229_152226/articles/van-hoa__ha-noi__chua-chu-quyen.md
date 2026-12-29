# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-chu-quyen`

- **Route:** `/van-hoa/ha-noi/chua-chu-quyen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-chu-quyen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-chu-quyen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-chu-quyen | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-chu-quyen | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-chu-quyen | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-chu-quyen | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-chu-quyen | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-chu-quyen | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-chu-quyen | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng Communal House' \| Chuẩn H1='Tay Dang Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Đường Lâm | cổ Đường Lâm Village | `untranslated_word` | Sót từ tiếng Việt "cổ" chưa dịch trong cụm tiếng Anh. | Duong Lam Ancient Village |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng亭' \| Chuẩn H1='タイダン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_word` | Sót từ tiếng Việt "cổ" chưa dịch trong cụm tiếng Nhật. | ドゥオンラム古村 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng 정자 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng 정자' \| Chuẩn H1='떠이당 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[12]` | Đền Ngự Dội | 응오이 사원 | `mistranslated_proper_noun` | Phiên âm sai tên địa danh "Ngự Dội" thành "응오이" (Ngôi). | 응으조이 사당 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Đường Lâm | cổ Đường Lâm 마을 | `untranslated_word` | Sót từ tiếng Việt "cổ" chưa dịch trong cụm tiếng Hàn. | 드엉럼 고촌 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng古亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng古亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Đình Tây Đằng | Tây Đằng古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng古亭' \| Chuẩn H1='西藤亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[13]` | Đình Thổ Tang | 土江亭 | `mistranslated_proper_noun` | Dịch sai chữ Hán-Việt "Tang" (桑) thành "江" (Giang). | 土桑亭 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[14]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_word` | Sót từ tiếng Việt "cổ" chưa dịch trong cụm tiếng Trung. | 唐林古村 |
| `ko` | 🔵 LOW | `title` | Chùa Chu Quyến - Hà Nội \| Deep Culture | 추 꾸옌 사찰 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
