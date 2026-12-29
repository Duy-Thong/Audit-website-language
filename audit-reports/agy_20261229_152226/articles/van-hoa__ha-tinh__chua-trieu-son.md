# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-trieu-son`

- **Route:** `/van-hoa/ha-tinh/chua-trieu-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-trieu-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-trieu-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-trieu-son | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-trieu-son | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-trieu-son | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-trieu-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Độ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Độ' \| Thực tế='Phổ Độ寺' \| Chuẩn H1='普渡寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感応寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Thanh Quang | Thanh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang寺' \| Chuẩn H1='タインヴァン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[12]` | Chùa Kim Quang | 金光学寺 | `wrong_proper_noun` | Dư chữ Hán '学' trong tên 'Chùa Kim Quang' (xuất hiện ở headings[12] và blocks[21]). | Sửa thành '金光寺'. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Độ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Độ' \| Thực tế='Phổ Độ 사찰' \| Chuẩn H1='포득사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn 사찰' \| Chuẩn H1='참선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Thanh Quang | Thanh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang 사찰' \| Chuẩn H1='타인꽝 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `title` | Chùa Triệu Sơn - Hà Tĩnh \| Deep Culture | 사오 찌에우선 - 하띤 \| Deep Culture | `mistranslation` | Từ 'Chùa' bị dịch sai thành '사오' ở title, h1, headings[0] và blocks[2]. | Sửa thành '찌에우선 사원'. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Độ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Độ | Phổ Độ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Độ' \| Thực tế='Phổ Độ寺' \| Chuẩn H1='普度寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Thanh Quang | Thanh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang寺' \| Chuẩn H1='清光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Triệu Sơn - Hà Tĩnh \| Deep Culture | 사오 찌에우선 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
