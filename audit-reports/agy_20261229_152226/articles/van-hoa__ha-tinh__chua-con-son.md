# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-con-son`

- **Route:** `/van-hoa/ha-tinh/chua-con-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-con-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-con-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-con-son | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-con-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Ngôi chùa cổ gần 600 năm tuổi dưới chân núi Thiên Nhẫn | ティエンニャン山の麓にある樹齢600年の古寺で | `mistranslation` | Dùng từ '樹齢600年' (tuổi thọ của cây) để chỉ tuổi của ngôi chùa. | Đổi thành '約600年の歴史を持つ古寺で'. |
| `de` | 🟡 MEDIUM | `description` | gắn liền với Danh nhân văn hóa Nguyễn Trãi | die mit dem Kulturgröße Nguyễn Trãi | `grammar` | Sai giống mạo từ tiếng Đức: 'Kulturgröße' là giống cái (die), ở cách Dativ phải dùng 'der', không phải 'dem'. | Sửa 'mit dem Kulturgröße' thành 'mit der Kulturgröße'. |
| `en` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Am - Diên Quang Tự' \| Thực tế='Am - Diên Quang Tự Pagoda' \| Chuẩn H1='Am Pagoda - Dien Quang Tu' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[5], blocks[11]` | vùng trung du | de la región del midland | `mixed_language` | Sót từ tiếng Anh 'midland' trong câu tiếng Tây Ban Nha. | Đổi thành 'de la región de tierras medias' hoặc 'de la región montañosa media'. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Phong Phạn | Phong Phạn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | Chùa Hưng Khánh | フンカイン寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Khánh' \| Thực tế='フンカイン寺' \| Chuẩn H1='興慶寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tự寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Am - Diên Quang Tự' \| Thực tế='Am - Diên Quang Tự寺' \| Chuẩn H1='アム寺 - 延光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Phong Phạn | Phong Phạn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Chùa Hưng Khánh | 흥카인 사원 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Khánh' \| Thực tế='흥카인 사원' \| Chuẩn H1='흥카인 사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Am - Diên Quang Tự' \| Thực tế='Am - Diên Quang Tự 사찰' \| Chuẩn H1='암 사원 - 지엔꽝 사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Phong Phạn | Phong Phạn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tự寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[22]` | Chùa Am - Diên Quang Tự | Am - Diên Quang Tự寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Am - Diên Quang Tự' \| Thực tế='Am - Diên Quang Tự寺' \| Chuẩn H1='庵寺 - 延光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Côn Sơn - Hà Tĩnh \| Deep Culture | 꼰선 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
