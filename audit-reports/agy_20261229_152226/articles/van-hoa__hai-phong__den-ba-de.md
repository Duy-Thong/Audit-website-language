# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/den-ba-de`

- **Route:** `/van-hoa/hai-phong/den-ba-de`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/den-ba-de
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__den-ba-de.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-ba-de | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/den-ba-de | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/den-ba-de | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[11]` | Trước sân là hình ảnh con thuyền chở tượng Bồ Tát | Vor dem Hof steht das Bild eines Bootes, das eine Buddha-Statue trägt | `mistranslation` | Dịch sai "tượng Bồ Tát" thành "Buddha-Statue" (tượng Phật). | eine Bodhisattva-Statue trägt |
| `fr` | 🟠 HIGH | `blocks[11]` | Trước sân là hình ảnh con thuyền chở tượng Bồ Tát | Devant la cour se trouve l'image d'un bateau transportant une statue de Bouddha | `mistranslation` | Dịch sai "tượng Bồ Tát" thành "statue de Bouddha" (tượng Phật). | une statue de Bodhisattva |
| `de` | 🟡 MEDIUM | `blocks[7]` | Hàng Tổng biết chuyện và bắt gia đình nộp phạt. | erfuhr der Hàng Tổng davon und zwang ihre Familie, eine Strafe zu zahlen. | `untranslated_term` | Để sót danh từ chung tiếng Việt "Hàng Tổng" không dịch nghĩa. | erfuhren die Dorfältesten davon |
| `en` | 🟡 MEDIUM | `blocks[18]` | Tháp Tường Long | Tường Long Tower | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long Tower' \| Chuẩn H1='Tuong Long Tower' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | Hàng Tổng biết chuyện và bắt gia đình nộp phạt. | le Hàng Tổng apprit l'affaire et obligea sa famille à payer une amende. | `untranslated_term` | Để sót danh từ chung tiếng Việt "Hàng Tổng" (chức dịch/làng tổng) không dịch nghĩa. | les notables du village apprirent l'affaire |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với chữ Hán (塔). | トゥオンロン塔 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Đồ Sơn, thành phố Hải Phòng. | 하이퐁시 도선坊에 속한 독산 기슭에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán (坊) vào giữa câu tiếng Hàn. | 하이퐁시 도선동에 속한 독산 기슭에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long 탑 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với Hangul (탑). | 뚜옹롱 탑 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với chữ Hán (塔). | 祥龙塔 |
| `ko` | 🔵 LOW | `title` | Đền Bà Đế - Hải Phòng \| Deep Culture | 바데 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
