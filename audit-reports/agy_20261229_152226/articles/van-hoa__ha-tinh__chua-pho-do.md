# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-pho-do`

- **Route:** `/van-hoa/ha-tinh/chua-pho-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-pho-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-pho-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-pho-do | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-pho-do | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-pho-do | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-pho-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks` | Chùa Phổ Độ | 포득사 | `wrong_name` | Dịch sai âm Hán-Hàn tên chùa: '포득사' nghĩa là Phổ Đức Tự, trong khi 'Phổ Độ' là '포도사'. | Sửa '포득사' thành '포도사' trên toàn bài. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Triệu, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Triệu Sơn' \| Thực tế='Triệu Sơn寺' \| Chuẩn H1='潮山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感応寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Kim Liên | Kim Liên寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên寺' \| Chuẩn H1='金蓮寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[21]` | Chùa Thanh Quang | タインヴァン寺 | `wrong_name` | Phiên âm sai 'Thanh Quang' thành 'タインヴァン' (Thanh Vân). | Sửa thành 'タインクアン寺' hoặc '清光寺'. |
| `ja` | 🟡 MEDIUM | `headings[13], blocks[23]` | Chùa Kim Quang | 金光学寺 | `wrong_name` | Thêm thừa chữ '学' vào tên chùa 'Kim Quang'. | Sửa thành '金光寺'. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Triệu, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Triệu Sơn' \| Thực tế='Triệu Sơn 사찰' \| Chuẩn H1='사오 찌에우선' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn 사찰' \| Chuẩn H1='참선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Kim Liên | Kim Liên 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên 사찰' \| Chuẩn H1='김련사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Triệu, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Triệu Sơn | Triệu Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Triệu Sơn' \| Thực tế='Triệu Sơn寺' \| Chuẩn H1='潮山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Kim Liên | Kim Liên寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên寺' \| Chuẩn H1='金莲寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Phổ Độ - Hà Tĩnh \| Deep Culture | 포득사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
