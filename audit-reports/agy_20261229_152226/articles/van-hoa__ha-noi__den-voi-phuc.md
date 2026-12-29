# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-voi-phuc`

- **Route:** `/van-hoa/ha-noi/den-voi-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-voi-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-voi-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-voi-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-voi-phuc | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-voi-phuc | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[14]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Một Cột | 일주사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='일주사' \| Chuẩn H1='못탑사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | số 362 phố Kim Mã, phường Giảng Võ, thành phố Hà Nội | 하노이시 자잉보坊 낌마 거리 362번지 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hán lẫn Hàn). | 하노이시 자잉보동 낌마 거리 362번지 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Một Cột | 一柱寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='一柱寺' \| Chuẩn H1='独柱寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Đền Voi Phục - Hà Nội \| Deep Culture | 보이푹 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
