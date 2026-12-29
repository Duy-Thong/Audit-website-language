# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-hai-ninh`

- **Route:** `/van-hoa/hai-phong/chua-hai-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-hai-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-hai-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hai-ninh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-hai-ninh | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-hai-ninh | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-hai-ninh | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hai-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-hai-ninh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-hai-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | theo bố cục hình chữ Công truyền thống | nach der traditionellen Công-đường-Anordnung errichtet | `wrong_cultural_term` | Bố cục kiến trúc 'hình chữ Công' (chữ 工) bị dịch nhầm thành 'Công-đường' (nhà công đường/cơ quan). | Đổi thành 'nach der traditionellen Grundrissform des Schriftzeichens Công (工)'. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh Communal House' \| Chuẩn H1='Hang Kenh Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu寺' \| Chuẩn H1='普照寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng寺' \| Chuẩn H1='ズーハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh亭' \| Chuẩn H1='ハンケン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Tòa Phật điện của Chùa Hải Ninh được xây dựng theo bố cục hình chữ Công truyền thống, gồm 7 gian tiền đường, 3 gian ống | 하이닌 사원의 불전은 전통적인 공(工)자 형태의 배치로 지어졌으며, 7칸의 전당, 3칸의 통랑, 3칸의 후궁으로 구성되어 있습니다. 각 항목은 균형 있게 배치되어 웅장하고 장엄한 건축 전체를 이루고 있습니다. 기와지 | `hanzi_in_ko` | Lẫn chữ Hán (工) trong văn bản tiếng Hàn. | Chuyển chữ Hán (工) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu 사찰' \| Chuẩn H1='포찌에우 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng 사찰' \| Chuẩn H1='즈하당 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh 정자' \| Chuẩn H1='딘 항껜' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu寺' \| Chuẩn H1='普照寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng寺' \| Chuẩn H1='余杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh古亭' \| Chuẩn H1='行渠亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Hải Ninh - Hải Phòng \| Deep Culture | 하이닌 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
