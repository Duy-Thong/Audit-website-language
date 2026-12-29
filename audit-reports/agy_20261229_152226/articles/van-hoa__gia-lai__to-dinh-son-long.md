# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/to-dinh-son-long`

- **Route:** `/van-hoa/gia-lai/to-dinh-son-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/to-dinh-son-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__to-dinh-son-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/to-dinh-son-long | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/to-dinh-son-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi Tower | `untranslated_word` | Dịch sót chữ 'đôi' trong 'Tháp đôi', tạo thành tên lai ghép lỗi 'đôi Tower'. | Twin Towers |
| `ja` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi塔 | `mixed_script` | Dịch sót chữ 'đôi' viết thường bằng chữ Latin ghép với chữ Hán '塔'. | 双塔 |
| `ko` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi 탑 | `mixed_script` | Dịch sót chữ 'đôi' bằng chữ Latin có dấu ghép với Hangul '탑'. | 쌍탑 |
| `zh` | 🟠 HIGH | `headings[9], blocks[16]` | Tháp đôi | đôi塔 | `mixed_script` | Dịch sót chữ 'đôi' bằng chữ Latin có dấu ghép với chữ Hán '塔'. | 双塔 |
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông Cathedral | `mistranslation` | 'Nhà thờ Lòng Sông' là nhà thờ / tiểu chủng viện, không phải nhà thờ chính tòa (Cathedral). | Lòng Sông Church |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn寺' \| Chuẩn H1='タムアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông大聖堂 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch nâng cấp sai thành '大聖堂' (nhà thờ chính tòa). | ロンソン教会 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn 사찰' \| Chuẩn H1='떰언 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Theo tư liệu Phật giáo Bình Định, Thiền sư Thiệt Đăng – Bửu Quang, đời thứ 35 dòng Lâm Tế, đã lập Giang Long Thiền thất | 빈딘 불교 자료에 따르면, 린지(臨濟) 종파 제35대 선사 티엣당 – 브우꽝이 18세기 중반경, 일부 자료에서는 1744년을 기점으로 쯔엉욱산에 장롱선실(江龍禪室)을 세웠습니다. 이후 이 시설은 현재 위치로 옮겨져 | `hanzi_in_ko` | Lẫn chữ Hán (室江濟禪臨龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (室江濟禪臨龍) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông 대성당 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch sai thành '대성당' (nhà thờ chính tòa). | 롱송 성당 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Tâm Ấn | Tâm Ấn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn寺' \| Chuẩn H1='心印寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà thờ Lòng Sông | Lòng Sông大教堂 | `mistranslation` | 'Nhà thờ Lòng Sông' bị dịch sai thành '大教堂' (nhà thờ chính tòa / đại giáo đường). | 泷江教堂 |
| `ja` | 🔵 LOW | `title` | Tổ Đình Sơn Long - Gia Lai \| Deep Culture | 祖庭ソンロン - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tổ Đình Sơn Long - Gia Lai \| Deep Culture | 조딘선롱 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
