# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam`

- **Route:** `/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__mieu-ba-chua-xu-nui-sam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | die Anrufung der Geister, die Rituale Túc yết – Xây chầu, die Hauptzeremonie und die Rückführung der Geister | `cultural_term_error` | Dịch nhầm 'Thỉnh sắc / Hồi sắc' thành gọi/đưa hồn ma. | die Einholung des kaiserlichen Dekrets (Thỉnh sắc) ... Rückführung des Dekrets (Hồi sắc) |
| `en` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | the Invocation of the Spirit Tablet, the Túc yết – Xây chầu ceremonies | `cultural_term_error` | 'Thỉnh sắc' là lễ rước sắc phong của vua, dịch thành 'Invocation of the Spirit Tablet' là sai. | the Procession of the Royal Decree (Thỉnh sắc) |
| `fr` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | l'invocation des esprits, les rites de Túc yết – Xây chầu, la grande cérémonie et le retour des esprits | `cultural_term_error` | Dịch nhầm 'Thỉnh sắc / Hồi sắc' thành triệu hồi/đưa linh hồn. | la procession du décret royal (Thỉnh sắc) ... le retour du décret royal (Hồi sắc) |
| `ko` | 🟠 HIGH | `title` | Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture | 사미산 바쭈아쓰 사당 - 안장 \| Deep Culture | `mistranslated` | Phiên âm sai tên Núi Sam thành '사미산' xuyên suốt bài viết. | 삼산 바쭈아쓰 사당 - 안장 \| Deep Culture |
| `en` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc (Bac De Mieu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc (Bac De Mieu) Pagoda' \| Chuẩn H1='Chua Ong Bac (Bac De Mieu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tay An Ancient Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tây An Cổ Tự' \| Thực tế='Tay An Ancient Pagoda' \| Chuẩn H1='Tây An Ancient Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc寺' \| Chuẩn H1='オンバック寺（北帝廟）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc 사찰' \| Chuẩn H1='오우 북 사원 (북제묘)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Miếu Bà Chúa Xứ Núi Sam tọa lạc dưới chân Núi Sam, phường Vĩnh Tế, tỉnh An Giang, là một trong những điểm đến tâm linh n | 사미산 바쭈아쓰 사당은 안장성 빈테坊 사미산 기슭에 위치하며, 남서부 지역의 유명한 영적 명소 중 하나입니다. 이곳은 주민과 관광객이 참배하러 오는 곳일 뿐만 아니라, 2024년 유네스코에 등재된 쩌우독 지역의 독특 | `hanzi_in_ko` | Lẫn chữ Hán (坊) trong văn bản tiếng Hàn. | Chuyển chữ Hán (坊) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc寺' \| Chuẩn H1='北帝庙（关帝庙）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture | サム山のバー・チュア・スー廟 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture | 사미산 바쭈아쓰 사당 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
