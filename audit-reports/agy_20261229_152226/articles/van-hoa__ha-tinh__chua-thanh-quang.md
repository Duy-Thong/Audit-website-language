# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-thanh-quang`

- **Route:** `/van-hoa/ha-tinh/chua-thanh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-thanh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-thanh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-thanh-quang | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-thanh-quang | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-thanh-quang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-thanh-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title` | Chùa Thanh Quang - Hà Tĩnh \| Deep Culture | タインヴァン寺 - ハティン省 \| Deep Culture | `wrong_proper_noun` | Tên 'Thanh Quang' bị dịch nhầm thành 'タインヴァン' (Thanh Vân/Văn) trong title, description, h1, headings và toàn bộ blocks. | Sửa thành 'タインクアン寺' (hoặc '清光寺') xuyên suốt bài. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感応寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Quang | Kim Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Quang' \| Thực tế='Kim Quang寺' \| Chuẩn H1='金光学寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Giai Lam | Giai Lam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giai Lam' \| Thực tế='Giai Lam寺' \| Chuẩn H1='ザイラム寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn 사찰' \| Chuẩn H1='참선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Quang | Kim Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Quang' \| Thực tế='Kim Quang 사찰' \| Chuẩn H1='김광사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Giai Lam | Giai Lam 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giai Lam' \| Thực tế='Giai Lam 사찰' \| Chuẩn H1='자이람 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[11]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Từ 'Chùa' bị dịch sai thành '사오' (trong cả headings[11] và blocks[20]). | Sửa thành '찌에우선 사원' hoặc '찌에우선 사찰'. |
| `ko` | 🟡 MEDIUM | `headings[12]` | Chùa Phổ Độ | 포득사 | `wrong_proper_noun` | 'Phổ Độ' bị phiên âm Hán-Hàn nhầm thành '포득' (Phổ Đức) trong headings[12] và blocks[21]. | Sửa thành '포도사' (보도사) hoặc '포도 사찰'. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Quang | Kim Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Quang' \| Thực tế='Kim Quang寺' \| Chuẩn H1='金光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Giai Lam | Giai Lam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giai Lam' \| Thực tế='Giai Lam寺' \| Chuẩn H1='嘉林寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Thanh Quang - Hà Tĩnh \| Deep Culture | 타인꽝 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
