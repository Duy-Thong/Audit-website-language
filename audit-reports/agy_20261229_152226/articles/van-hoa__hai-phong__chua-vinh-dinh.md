# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-vinh-dinh`

- **Route:** `/van-hoa/hai-phong/chua-vinh-dinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-vinh-dinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-vinh-dinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-vinh-dinh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-vinh-dinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[12]` | những pho tượng Phật và tượng thờ như A Di Đà, Hộ Pháp, Đức Ông | Buddha statues and worship statues such as Amitabha, Dharma Protectors, and the Earth God | `mistranslation` | Dịch sai "Đức Ông" (vị thánh bảo hộ chùa/Cấp Cô Độc) thành "Earth God" (Thổ Địa). | Amitabha, Dharma Protectors, and Duc Ong (Anathapindika) |
| `de` | 🟡 MEDIUM | `blocks[10]` | gồm 5 gian tiền đường và 3 gian Phật điện. | und umfasst 5 Joche der Tiền Đường und 3 Joche des Phật Điện. | `untranslated_term` | Để sót từ tiếng Việt "Tiền Đường", "Phật Điện" trong câu tiếng Đức (lặp lại ở blocks[12]). | und umfasst 5 Joche der Vorhalle und 3 Joche der Buddha-Halle. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Nhân Trai | Nhân Trai Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai Pagoda' \| Chuẩn H1='Nhan Trai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[10]` | gồm 5 gian tiền đường và 3 gian Phật điện. | comprenant 5 travées de tiền đường et 3 travées de Phật điện. | `untranslated_term` | Để sót từ tiếng Việt "tiền đường", "Phật điện" trong câu tiếng Pháp (lặp lại ở blocks[12]). | comprenant 5 travées de salle antérieure et 3 travées de sanctuaire de Bouddha. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với chữ Hán (寺). | ニャンチャイ寺 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Điểm đáng chú ý của Chùa Vĩnh Đình nằm ở bố cục kiến trúc truyền thống. Công trình được xây dựng theo kiểu chữ Đinh quen | 빈딘 사원의 주목할 만한 점은 전통적인 건축 배치에 있습니다. 건축물은 베트남 사원 건축에서 익숙한 정(丁)자형으로 지어졌으며, 5칸의 전당과 3칸의 불전으로 구성되어 있습니다. 각 부분은 서로 연결되도록 배치되어 | `hanzi_in_ko` | Lẫn chữ Hán (丁) trong văn bản tiếng Hàn. | Chuyển chữ Hán (丁) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[25]` | Chùa Hang | 쭈아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='쭈아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với Hangul (사찰). | 년짜이 사원 |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[14], blocks[24]` | Chùa Hang | hang寺 | `mixed_script` | Trộn chữ Latin viết thường (hang) với chữ Hán (寺). | 洞寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với chữ Hán (寺). | 仁斋寺 |
| `ko` | 🔵 LOW | `title` | Chùa Vĩnh Đình - Hải Phòng \| Deep Culture | 빈딘 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
