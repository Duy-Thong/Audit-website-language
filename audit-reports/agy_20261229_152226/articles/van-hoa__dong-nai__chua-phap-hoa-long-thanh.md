# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-phap-hoa-long-thanh`

- **Route:** `/van-hoa/dong-nai/chua-phap-hoa-long-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-phap-hoa-long-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-phap-hoa-long-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 10 | 0 | 9 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-phap-hoa-long-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức Zen Monastery | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền viện Trúc Lâm Trí Đức' \| Thực tế='Trúc Lâm Trí Đức Zen Monastery' \| Chuẩn H1='Truc Lam Tri Duc Zen Monastery' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[11]` | ...với các không gian chính gồm tiền điện, chánh điện và hậu Tổ. | ...avec les espaces principaux comprenant le tiền điện, le chánh điện et le hậu Tổ. | `untranslated_term` | Để sót các từ tiếng Việt 'tiền điện', 'chánh điện', 'hậu Tổ' trong câu tiếng Pháp mà không dịch. | Dịch sang tiếng Pháp: 'le vestibule (tiền điện), le sanctuaire principal (chánh điện) et la salle des patriarches (hậu Tổ)'. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[7]` | Chùa Cồ Đàm | Cồ Đàm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Phiên âm sang katakana 'コーダム寺' hoặc dùng tên Hán-Việt '瞿曇寺'. |
| `ja` | 🟡 MEDIUM | `headings[8]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức禅寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '禅寺' (cũng lặp lại ở blocks[17]). | Sửa thành '竹林智徳禅院' hoặc 'チュックラム・チードゥック禅院'. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Kiến trúc Chùa Pháp Hoa được tổ chức theo bố cục dạng chữ Công, với các không gian chính gồm tiền điện, chánh điện và hậ | 파프호아 사의 건축은 '공(工)'자 형태의 배치로 구성되어 있으며, 주요 공간으로는 전전(前殿), 정전(正殿), 후조(後祖)가 있습니다. 건축물은 견고한 구조를 사용한 반면, 겹처마 지붕 구조는 북종 사찰 건축의 익 | `hanzi_in_ko` | Lẫn chữ Hán (前工後正殿祖) trong văn bản tiếng Hàn. | Chuyển chữ Hán (前工後正殿祖) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cồ, Đàm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Cồ Đàm | Cồ Đàm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cồ Đàm' \| Thực tế='Cồ Đàm 사찰' \| Chuẩn H1='꼬담 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức 선사 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức 선사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền viện Trúc Lâm Trí Đức' \| Thực tế='Trúc Lâm Trí Đức 선사' \| Chuẩn H1='죽림 지덕 선원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Pháp Hoa tọa lạc tại xã An Phước, tỉnh Đồng Nai. Ngôi chùa được biết đến qua dấu ấn hành đạo của cố Hòa thượng Thíc | 파프호아 사는 동나이성 안프억 사에 자리하고 있습니다. 이 사찰은 고(故) 틱 티엔 탕(Thích Thiện Thắng) 화상의 수행과 포교의 흔적, 그리고 주민들을 위한 남약 치료 활동으로 잘 알려져 있습니다. 파 | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Pháp Hoa tọa lạc tại xã An Phước, tỉnh Đồng Nai. Ngôi chùa được biết đến qua dấu ấn hành đạo của cố Hòa thượng Thíc | 파프호아 사는 동나이성 안프억 사에 자리하고 있습니다. 이 사찰은 고(故) 틱 티엔 탕(Thích Thiện Thắng) 화상의 수행과 포교의 흔적, 그리고 주민들을 위한 남약 치료 활동으로 잘 알려져 있습니다. 파 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thiện, Thắng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[12]` | Chùa Tịnh Nghiêm | 뚜이응이엠 사찰 | `mistranslation` | Phiên âm sai 'Tịnh' thành '뚜이' (Tuy) (cũng lặp lại ở blocks[21]). | Sửa '뚜이응이엠 사찰' thành '띤응이엠 사찰' hoặc '정엄사'. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Chùa Cồ Đàm | Cồ Đàm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Dịch sang Hán tự '瞿昙寺'. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Thiền viện Trúc Lâm Trí Đức | Trúc Lâm Trí Đức禅院 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '禅院' (cũng lặp lại ở blocks[17]). | Dịch sang Hán tự '竹林智德禅院'. |
| `ja` | 🔵 LOW | `title` | Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture | ロンタイン・ファップホア寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture | 파프호아롱타인 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
