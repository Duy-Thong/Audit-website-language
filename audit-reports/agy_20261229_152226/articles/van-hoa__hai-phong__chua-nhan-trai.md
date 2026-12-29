# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-nhan-trai`

- **Route:** `/van-hoa/hai-phong/chua-nhan-trai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-nhan-trai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-nhan-trai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-nhan-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | Im Statuensystem der Pagode gibt es den Cửu Long-Turm sowie viele Buddha-Statuen. | `mistranslation` | Dịch sai "tòa Cửu Long" thành "Cửu Long-Turm" (tháp Cửu Long). | die Cửu-Long-Skulpturengruppe |
| `de` | 🟠 HIGH | `blocks[8]` | Không gian kiến trúc gắn kết với hệ thống thờ tự và những di vật được lưu giữ qua thời gian. | Der architektonische Raum ist mit dem Kultursystem und den im Laufe der Zeit erhaltenen Relikten verbunden. | `mistranslation` | Dịch nhầm "hệ thống thờ tự" thành "Kultursystem" (hệ thống văn hóa) thay vì hệ thống thờ cúng. | mit dem Kultsystem |
| `es` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | En el sistema de estatuas de la pagoda hay un edificio Cuu Long junto con muchas estatuas de Buda. | `mistranslation` | Dịch sai "tòa Cửu Long" (tượng/bệ thờ) thành "edificio Cuu Long" (tòa nhà). | hay un conjunto escultórico Cuu Long |
| `fr` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | Dans le système de statues de la pagode, il y a la tour Cửu Long ainsi que de nombreuses statues de Bouddha. | `mistranslation` | Dịch sai "tòa Cửu Long" (tượng/bệ Cửu Long Phật đản sinh) thành "tour Cửu Long" (tháp Cửu Long). | il y a le groupe statuaire Cửu Long (des Neuf Dragons) |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[22]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với chữ Hán (寺). | ヴィン・ディン寺 |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[26]` | Chùa Hang | 쭈아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='쭈아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại thôn Nhân Trai, xã Kiến Hưng, thành phố Hải Phòng. | 하이퐁시 끼엔흥社 년짜이 마을에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán (社) vào giữa câu tiếng Hàn. | 하이퐁시 끼엔흥사 년짜이 마을에 위치해 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Quần thể chùa mang phong cách kiến trúc truyền thống, trong đó tòa Tam bảo được bố trí theo kiểu chữ Đinh. Không gian ki | 사원 건축군은 전통 건축 양식을 지니고 있으며, 그중 삼보전은 정(丁)자 형태로 배치되어 있습니다. 건축 공간은 예배 체계 및 시간을 거쳐 보존된 유물들과 결합되어 있습니다. 년짜이 사원의 주목할 만한 가치는 막 왕 | `hanzi_in_ko` | Lẫn chữ Hán (丁) trong văn bản tiếng Hàn. | Chuyển chữ Hán (丁) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `description` | tại Xã Kiến Hưng, TP. Hải Phòng | 하이퐁시 끼엔흥社 | `mixed_script` | Trộn chữ Hán (社) vào giữa câu tiếng Hàn. | 하이퐁시 끼엔흥사 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với Hangul (사찰). | 빈딘 사원 |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[22]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[14], blocks[26]` | Chùa Hang | hang寺 | `mixed_script` | Trộn chữ Latin viết thường (hang) với chữ Hán (寺). | 洞寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với chữ Hán (寺). | 永亭寺 |
| `ko` | 🔵 LOW | `title` | Chùa Nhân Trai - Hải Phòng \| Deep Culture | 년짜이 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
