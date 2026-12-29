# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/hoang-thanh-thang-long`

- **Route:** `/van-hoa/ha-noi/hoang-thanh-thang-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/hoang-thanh-thang-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__hoang-thanh-thang-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/hoang-thanh-thang-long | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/hoang-thanh-thang-long | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/hoang-thanh-thang-long | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/hoang-thanh-thang-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh祠' \| Chuẩn H1='クアンタイン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh 사당' \| Chuẩn H1='꽌타인 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Chùa Một Cột | 일주사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='일주사' \| Chuẩn H1='못탑사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | từ thời Đại La (thế kỷ VII–IX) | 다이로 시대(7~9세기)에 | `wrong_name` | Sai tên thời kỳ/địa danh 'Đại La' bị phiên âm thành '다이로' (như Đại Lộ) thay vì '다이라'. | 다이라 시대(7~9세기)에 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Cột cờ Hà Nội | 하노이 기둥 | `mistranslation` | Dịch sai nghĩa: '하노이 기둥' nghĩa là 'cột/trụ Hà Nội', bỏ sót yếu tố 'cờ' (Cột cờ). | 하노이 깃대 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Đền Quán Thánh | Quán Thánh庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Quán Thánh' \| Thực tế='Quán Thánh庙' \| Chuẩn H1='真武观' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Chùa Một Cột | 一柱寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='一柱寺' \| Chuẩn H1='独柱寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Hoàng thành Thăng Long - Hà Nội \| Deep Culture | 탕롱 황성 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
