# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/dong-quan-am`

- **Route:** `/van-hoa/da-nang/dong-quan-am`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/dong-quan-am
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__dong-quan-am.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/dong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/dong-quan-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Thế Âm' \| Thực tế='Quán Thế Âm Pagoda' \| Chuẩn H1='Quan The Am Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm Pagoda' \| Chuẩn H1='Tu Tam Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `description` | Được phát hiện năm 1956, nơi đây... | Quan Am Cave is a magnificent karst cave located within Kim Son Mountain... | `omission` | Bản dịch tiếng Anh bỏ sót năm phát hiện 1956 có trong bản tiếng Việt. | Bổ sung thông tin năm phát hiện 1956 (Discovered in 1956...) vào description. |
| `es` | 🟡 MEDIUM | `description` | Được phát hiện năm 1956, nơi đây... | La Cueva de Quan Am es una cueva kárstica majestuosa situada en el corazón del monte Kim Son... | `omission` | Bản dịch tiếng Tây Ban Nha bỏ sót năm phát hiện 1956 có trong bản tiếng Việt. | Bổ sung thông tin năm phát hiện 1956 (Descubierta en 1956...) vào description. |
| `fr` | 🟡 MEDIUM | `description` | Được phát hiện năm 1956, nơi đây... | La Grotte de Quan Âm est une grotte karstique majestueuse située au cœur du mont Kim Sơn... | `omission` | Bản dịch tiếng Pháp bỏ sót năm phát hiện 1956 có trong bản tiếng Việt. | Bổ sung thông tin năm phát hiện 1956 (Découverte en 1956...) vào description. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thế) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Thế Âm' \| Thực tế='Quán Thế Âm寺' \| Chuẩn H1='観世音寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thế) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Thế Âm' \| Thực tế='Quán Thế Âm 사찰' \| Chuẩn H1='꽌테암 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Thái Sơn | Thái Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm 사찰' \| Chuẩn H1='뚜땀 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Câu chuyện phát hiện Động Quan Âm được nhắc đến cùng Hòa thượng Thích Pháp Nhãn – người khai sơn Chùa Quán Thế Âm. Theo | 관음동 발견 이야기는 관세음사(Chùa Quán Thế Âm)를 개산한 틱 팝년(Thích Pháp Nhãn) 스님과 함께 언급됩니다. 사찰에 전해지는 이야기에 따르면, 1956년 스님이 관세음보살에 대한 신몽을 꾼 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thế, Nhãn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thế) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Quán Thế Âm | Quán Thế Âm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quán Thế Âm' \| Thực tế='Quán Thế Âm寺' \| Chuẩn H1='观音寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Động Quan Âm - Đà Nẵng \| Deep Culture | 洞観音 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Động Quan Âm - Đà Nẵng \| Deep Culture | 관음동 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
