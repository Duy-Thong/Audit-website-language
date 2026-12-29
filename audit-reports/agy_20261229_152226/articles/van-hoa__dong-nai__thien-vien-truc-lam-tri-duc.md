# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc`

- **Route:** `/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__thien-vien-truc-lam-tri-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[7]` | được khởi công xây dựng vào ngày 2/5/2009 | Le Thiền viện Trúc Lâm Trí Đức a été inauguré le 2 mai 2009 | `mistranslation` | Dịch sai nghĩa 'khởi công xây dựng' thành 'a été inauguré' (được khánh thành), mâu thuẫn với thông tin khánh thành vào tháng 1/2011 ở cuối cùng đoạn văn. | La construction du Thiền viện Trúc Lâm Trí Đức a débuté le 2 mai 2009 |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa Long Thành' \| Thực tế='Pháp Hoa Long Thành Pagoda' \| Chuẩn H1='Phap Hoa Long Thanh Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quốc Ân Khải Tường' \| Thực tế='Quốc Ân Khải Tường Pagoda' \| Chuẩn H1='Quoc An Khai Tuong Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa Long Thành' \| Thực tế='Pháp Hoa Long Thành寺' \| Chuẩn H1='ロンタイン・ファップホア寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cồ, Đàm寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cồ Đàm' \| Thực tế='Cồ Đàm寺' \| Chuẩn H1='コーダム寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quốc, Khải, Tường寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quốc Ân Khải Tường' \| Thực tế='Quốc Ân Khải Tường寺' \| Chuẩn H1='クオック・アン・カイ・トゥオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa Long Thành' \| Thực tế='Pháp Hoa Long Thành 사찰' \| Chuẩn H1='파프호아롱타인 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cồ, Đàm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cồ Đàm' \| Thực tế='Cồ Đàm 사찰' \| Chuẩn H1='꼬담 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quốc, Khải, Tường) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quốc Ân Khải Tường' \| Thực tế='Quốc Ân Khải Tường 사찰' \| Chuẩn H1='꾸옥언카이즈엉 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa Long Thành | Pháp Hoa Long Thành寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa Long Thành' \| Thực tế='Pháp Hoa Long Thành寺' \| Chuẩn H1='法华龙城寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cồ, Đàm寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cồ Đàm' \| Thực tế='Cồ Đàm寺' \| Chuẩn H1='古潭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quốc, Khải, Tường寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Quốc Ân Khải Tường | Quốc Ân Khải Tường寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quốc Ân Khải Tường' \| Thực tế='Quốc Ân Khải Tường寺' \| Chuẩn H1='国恩启祥寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `de` | 🔵 LOW | `blocks[7]` | được khởi công xây dựng vào ngày 2/5/2009 | wurde am 2.5.2009 auf einer Fläche von etwa 10,5 Hektar Baubeginn begonnen. | `grammar` | Lỗi ngữ pháp tiếng Đức: lặp cấu trúc 'wurde ... Baubeginn begonnen'. | Mit dem Bau der Einrichtung wurde am 2.5.2009 auf einer Fläche von etwa 10,5 Hektar begonnen. |
| `ja` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture | チュック・ラム・チ・ドゥック禅院 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture | 죽림 지덕 선원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
