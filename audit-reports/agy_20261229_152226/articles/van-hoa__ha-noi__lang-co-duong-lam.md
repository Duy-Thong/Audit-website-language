# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-co-duong-lam`

- **Route:** `/van-hoa/ha-noi/lang-co-duong-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-co-duong-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-co-duong-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-co-duong-lam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-co-duong-lam | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-co-duong-lam | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 7 | 1 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-co-duong-lam | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-co-duong-lam | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `description, blocks[5]` | vùng xứ Đoài | der Region Xoai | `wrong_name` | Sai tên địa danh: 'Đoài' bị viết nhầm thành 'Xoai'. | der Region Đoài |
| `fr` | 🟠 HIGH | `description, blocks[5]` | vùng xứ Đoài | la région de Xoai | `wrong_name` | Sai tên địa danh: 'Đoài' bị viết nhầm thành 'Xoai'. | la région de Đoài |
| `zh` | 🟠 HIGH | `description, blocks[5]` | xứ Đoài | 沱派地区 | `wrong_name` | Dịch sai địa danh 'xứ Đoài' thành '沱派地区' (không tồn tại). | 兑地（Xứ Đoài） |
| `en` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng Communal House' \| Chuẩn H1='Tay Dang Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến Pagoda' \| Chuẩn H1='Chu Quyen Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng亭' \| Chuẩn H1='タイダン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (cổ, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến寺' \| Chuẩn H1='チュア・チュー・クエン' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng 정자 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng 정자' \| Chuẩn H1='떠이당 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (cổ, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến 사찰' \| Chuẩn H1='추 꾸옌 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[13]` | Đền Ngự Dội | 응오이 사원 | `wrong_name` | Sai tên địa danh 'Ngự Dội' bị phiên âm nhầm thành '응오이' (Ngôi). | 응으조이 사당 |
| `ko` | 🟡 MEDIUM | `title, h1, blocks[4]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_name` | Phiên âm sai địa danh 'Đường Lâm' thành '동라암' (giống Đông La Am). | 드엉람 고대 마을 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng古亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng古亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Đình Tây Đằng | Tây Đằng古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng古亭' \| Chuẩn H1='西藤亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Thành cổ Sơn Tây | Thành cổ Sơn Tây | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (cổ, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Chu Quyến | Chu Quyến寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến寺' \| Chuẩn H1='朱娟寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đình Thổ Tang | 土江亭 | `wrong_name` | Sai tên địa danh: 'Thổ Tang' bị dịch nhầm 'Tang' thành '江' (Giang). | 土唐亭 |
| `de` | 🔵 LOW | `blocks[4]` | hệ thống di sản vật thể và phi vật thể | System materieller und immaterieller Erbes | `grammar` | Sai biến cách tính từ tiếng Đức: danh từ giống trung số ít 'Erbes' phải đi với 'materiellen und immateriellen'. | System materiellen und immateriellen Erbes |
| `es` | 🔵 LOW | `blocks[5]` | cây đa | árboles de higuera | `mistranslation` | 'Cây đa' là cây đa (baniano), dịch thành 'higuera' (cây sung/cây vả) chưa chính xác về mặt văn hóa. | árboles banianos |
| `ko` | 🔵 LOW | `title` | Làng cổ Đường Lâm - Hà Nội \| Deep Culture | 동라암 고대 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
