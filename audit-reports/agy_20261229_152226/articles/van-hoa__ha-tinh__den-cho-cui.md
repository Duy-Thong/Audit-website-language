# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/den-cho-cui`

- **Route:** `/van-hoa/ha-tinh/den-cho-cui`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/den-cho-cui
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__den-cho-cui.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-cho-cui | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/den-cho-cui | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/den-cho-cui | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/den-cho-cui | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/den-cho-cui | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[7]` | Đền Chợ Củi, còn gọi là Thánh Mẫu Linh Từ, trước hết là nơi thờ Thánh Mẫu... | 集市柴祠，又称圣母女祠，首先是供奉圣母的地方... | `wrong_proper_noun` | 'Thánh Mẫu Linh Từ' bị dịch sai thành '圣母女祠' (Nữ Từ) thay vì '圣母灵祠' (trong description và blocks[7]). | Sửa thành '圣母灵祠'. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá (Thach Dong Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá (Thach Dong Tu) Pagoda' \| Chuẩn H1='Stone Pagoda (Thach Dong Tu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá寺' \| Chuẩn H1='石寺（石洞寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | ...với hệ thống ban thờ Ngọc Hoàng, Thánh Mẫu, các Quan, Chầu, Hoàng, Cô, Cậu... | ...玉皇、聖母、各関、朝、皇、娘、坊の祭壇体系を有しています... | `wrong_cultural_term` | Dùng sai chữ Hán cho 'các Quan' ('各関' nghĩa là cửa ải, thay vì '官' hoặc phiên âm katakana). | Dùng phiên âm katakana hoặc chữ Hán phù hợp cho hệ thống Tứ Phủ (vd: 官, 朝, 皇, 姑, cậu). |
| `ja` | 🟡 MEDIUM | `headings[3]` | Dấu thiêng Quan Hoàng Mười giữa đất xứ Nghệ | ゲアの地におけるクアンホアンムオイの聖痕 | `wrong_proper_noun` | Địa danh 'xứ Nghệ' bị phiên âm thiếu/sai thành 'ゲア' (trong description, headings[3], blocks[4], [7], [13]). | Sửa thành 'ゲアン地方' hoặc 'ゲティン地方'. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Về kiến trúc, đền có cấu trúc chữ Tam, gồm Tam Quan, Hạ điện, Trung điện và Thượng điện. Những lớp mái, cấu kiện gỗ, hoà | 건축적으로 사당은 삼(三)자 구조로 되어 있으며, 삼관, 하전, 중전, 상전으로 구성됩니다. 여러 겹의 지붕, 목재 부재, 현판, 주련, 제기들은 수 세기를 거쳐온 신앙 건축물의 고풍스럽고 엄숙한 아름다움을 만들어냅 | `hanzi_in_ko` | Lẫn chữ Hán (三) trong văn bản tiếng Hàn. | Chuyển chữ Hán (三) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá 사찰' \| Chuẩn H1='석굴사 (석동사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Đền Chợ Củi hiện thuộc xã Nghi Xuân, tỉnh Hà Tĩnh, nằm bên bờ Nam sông Lam, dưới chân núi Tam Kỳ, trong một không gian s | 쩌꾸이 사당은 현재 하띤성 응이쑤언사에 속하며, 럼강 남쪽 기슭, 땀끼산 아래 응이쑤언 땅의 아름다운 산수 공간에 자리하고 있습니다. 레쏘 시대부터 이어져 온 역사를 지니고 1993년 국가급 역사-건축예술 유적으로 | `hanzi_in_ko` | Lẫn chữ Hán (母神) trong văn bản tiếng Hàn. | Chuyển chữ Hán (母神) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Đền Cả - Dinh Đô Quan Hoàng Mười | 大庙-黄十官祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Cả - Dinh Đô Quan Hoàng Mười' \| Thực tế='大庙-黄十官祠' \| Chuẩn H1='大庙 - 十皇爷都城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá寺' \| Chuẩn H1='石寺（石洞寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[2]` | Đền Chợ Củi – tìm về chốn thiêng Quan Hoàng Mười bên sông Lam | 集市柴祠——寻访蓝江畔十皇子的神圣之地 | `wrong_cultural_term` | 'Quan Hoàng Mười' bị dịch thành '十皇子' (Thập Hoàng Tử) ở headings[2], [3] và blocks[4], [7], [8], [9], [13], không nhất quán với '十皇爷' ở bài khác. | Sửa thành '十皇爷' hoặc '黄十官'. |
| `de` | 🔵 LOW | `headings[4]` | Nép mình bên sông Lam, giữ nét cổ kính của một miền tín ngưỡng | Eingebettet am Ufer des Lam-Flusses, bewahrt es den alten Charme einer Glaubensregion | `grammar_error` | Dùng sai giống đại từ 'es' (trung tính) để chỉ 'der Chợ Củi-Tempel' (giống đực) ở headings[4] và blocks[10]. | Đổi 'bewahrt es' thành 'bewahrt er'. |
| `ko` | 🔵 LOW | `title` | Đền Chợ Củi - Hà Tĩnh \| Deep Culture | 쩌꾸이 사당 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
