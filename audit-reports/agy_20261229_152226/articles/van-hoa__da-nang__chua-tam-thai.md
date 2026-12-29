# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-tam-thai`

- **Route:** `/van-hoa/da-nang/chua-tam-thai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-tam-thai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-tam-thai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 9 | 0 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-tam-thai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description` | Khởi dựng năm 1630, ngôi cổ tự... | Die Pagode Tam Thai ist eine fast 400 Jahre alte Nationalpagode auf dem Gipfel des Thủy Sơn... | `omission` | Bản dịch tiếng Đức bỏ sót năm khởi dựng 1630 có trong bản tiếng Việt. | Bổ sung năm khởi dựng 1630 (1630 gegründet...) vào description. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm Pagoda' \| Chuẩn H1='Tu Tam Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Ứng - Ngũ Hành Sơn' \| Thực tế='Linh Ứng - Ngũ Hành Sơn Pagoda' \| Chuẩn H1='Linh Ung Pagoda - Marble Mountains' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `description` | Khởi dựng năm 1630, ngôi cổ tự... | Tam Thai Pagoda is a nearly 400-year-old ancient national pagoda located on the summit of Thuy Son Mountain... | `omission` | Bản dịch tiếng Anh bỏ sót năm khởi dựng 1630 có trong bản tiếng Việt. | Bổ sung năm khởi dựng 1630 (Founded in 1630...) vào description. |
| `es` | 🟡 MEDIUM | `description` | Khởi dựng năm 1630, ngôi cổ tự... | La Pagoda Tam Thai es una pagoda nacional de casi 400 años de antigüedad situada en la cima del Monte Thuy Son... | `omission` | Bản dịch tiếng Tây Ban Nha bỏ sót năm khởi dựng 1630 có trong bản tiếng Việt. | Bổ sung năm khởi dựng 1630 (Fundada en 1630...) vào description. |
| `fr` | 🟡 MEDIUM | `description` | Khởi dựng năm 1630, ngôi cổ tự... | La pagode Tam Thai est une pagode nationale ancienne de près de 400 ans, située au sommet du mont Thuy Son... | `omission` | Bản dịch tiếng Pháp bỏ sót năm khởi dựng 1630 có trong bản tiếng Việt. | Bổ sung năm khởi dựng 1630 (Fondée en 1630...) vào description. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ứng, Ngũ, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Ứng - Ngũ Hành Sơn' \| Thực tế='Linh Ứng - Ngũ Hành Sơn寺' \| Chuẩn H1='リンウン寺 - 五行山' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Tổng thể chùa Tam Thai được bố trí theo hình chữ “Vương” (王) trên địa hình núi Thủy Sơn. Từ hệ thống bậc đá men theo sườ | 땀타이 사찰 전체는 투이선 산의 지형에 따라 '왕(王)'자 형태로 배치되어 있습니다. 산비탈을 따라 이어지는 돌계단을 따라가면 삼관문을 지나 사찰 마당으로 들어서게 됩니다. 삼관문은 누각 구조와 기와지붕으로 주변 암 | `hanzi_in_ko` | Lẫn chữ Hán (王) trong văn bản tiếng Hàn. | Chuyển chữ Hán (王) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm 사찰' \| Chuẩn H1='뚜땀 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ứng, Ngũ, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Ứng - Ngũ Hành Sơn' \| Thực tế='Linh Ứng - Ngũ Hành Sơn 사찰' \| Chuẩn H1='린응 사원 - 응우하인선' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thái Sơn | Thái Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Tam Thai được dựng vào khoảng năm 1630. Sau biến động thời Tây Sơn, ngôi chùa xuống cấp và đến năm 1825, vua Minh M | 땀타이 사찰은 1630년경에 세워졌습니다. 떠이선 시대의 변란 이후 사찰은 퇴락했고, 1825년 응우옌 왕조의 제2대 황제 민망 황제가 땀타이 사찰을 벽돌과 기와로 복원하도록 했습니다. 이때 사찰은 '어제삼태사(御製 | `hanzi_in_ko` | Lẫn chữ Hán (三台寺御製) trong văn bản tiếng Hàn. | Chuyển chữ Hán (三台寺御製) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Dấu tích rõ nét nhất của giai đoạn này còn được lưu giữ qua “quả tim lửa”, một tấm kim bài bằng đồng hình lá đề có những | 이 시기의 가장 뚜렷한 흔적은 '불꽃 심장'으로 남아 있는데, 이는 불꽃이 둘러싼 나뭇잎 모양의 동제 금패입니다. 앞면에는 민망 황제의 친필로 한자로 된 글이 새겨져 있고, 뒷면에는 '명명육년길일조(明命六年吉日造)' | `hanzi_in_ko` | Lẫn chữ Hán (六吉命年日明造) trong văn bản tiếng Hàn. | Chuyển chữ Hán (六吉命年日明造) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ứng, Ngũ, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Linh Ứng - Ngũ Hành Sơn | Linh Ứng - Ngũ Hành Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Ứng - Ngũ Hành Sơn' \| Thực tế='Linh Ứng - Ngũ Hành Sơn寺' \| Chuẩn H1='灵应寺 - 五行山' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Tam Thai - Đà Nẵng \| Deep Culture | タムタイ寺 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Tam Thai - Đà Nẵng \| Deep Culture | 땀타이 사찰 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
