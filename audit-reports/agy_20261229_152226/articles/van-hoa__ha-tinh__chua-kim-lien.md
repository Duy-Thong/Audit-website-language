# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-kim-lien`

- **Route:** `/van-hoa/ha-tinh/chua-kim-lien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-kim-lien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-kim-lien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-kim-lien | 🟠 HIGH | 10 | 1 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-kim-lien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-kim-lien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[21]` | Chùa Phổ Độ | 포득사 | `wrong_name` | Sai tên chùa: "Phổ Độ" (普度) bị dịch thành "포득사" (Phổ Đức tự), đúng phải là "포도사". | 포도사 |
| `de` | 🟡 MEDIUM | `blocks[12]` | Pháp đàn hướng về thân quyến... | Das Pháp đàn richtete sich an Verwandte... | `untranslated_term` | Sót danh từ tiếng Việt "Pháp đàn" chưa dịch trong câu tiếng Đức. | Der Gebetsaltar richtete sich an Verwandte... |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá (Thach Dong Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá (Thach Dong Tu) Pagoda' \| Chuẩn H1='Stone Pagoda (Thach Dong Tu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[12]` | Pháp đàn hướng về thân quyến... | Le pháp đàn était dédié aux proches... | `untranslated_term` | Sót danh từ tiếng Việt "pháp đàn" chưa dịch trong câu tiếng Pháp. | L'autel de prière était dédié aux proches... |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Ngã ba Đồng Lộc | Ngã ba Đồng Lộc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngã, Đồng, Lộc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[23]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả祠 - Quan Hoàng Mười邸 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Ngã ba Đồng Lộc | Ngã ba Đồng Lộc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngã, Đồng, Lộc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng 사찰' \| Chuẩn H1='대웅사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá 사찰' \| Chuẩn H1='석굴사 (석동사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | 추아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='추아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[23]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả 사당 - Quan Hoàng Mười 저택 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả, Mười) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[22]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Sai từ loại: "Chùa" bị dịch nhầm thành "사오", đúng phải là "찌에우선 사찰" hoặc "조산사". | 찌에우선 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Ngã ba Đồng Lộc | Ngã ba Đồng Lộc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngã, Đồng, Lộc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | 香寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='香寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `headings[8..9], blocks[18..19]` | Chùa Đại Hùng, Chùa Đá (Thạch Động Tự) | Đại Hùng寺, Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 大雄寺、石寺（石洞寺） |
| `ko` | 🔵 LOW | `title` | Chùa Kim Liên - Hà Tĩnh \| Deep Culture | 김련사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[8..9], blocks[18..19]` | Chùa Đại Hùng, Chùa Đá (Thạch Động Tự) | Đại Hùng寺, Đá寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 大雄寺、石寺（石洞寺） |
