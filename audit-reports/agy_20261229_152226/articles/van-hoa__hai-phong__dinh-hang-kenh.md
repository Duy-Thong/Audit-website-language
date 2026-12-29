# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/dinh-hang-kenh`

- **Route:** `/van-hoa/hai-phong/dinh-hang-kenh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/dinh-hang-kenh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__dinh-hang-kenh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/dinh-hang-kenh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/dinh-hang-kenh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/dinh-hang-kenh | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/dinh-hang-kenh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/dinh-hang-kenh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/dinh-hang-kenh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/dinh-hang-kenh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5,7,8,10,13,14]` | Đình Hàng Kênh | Der Hàng Kênh-Gemeinschaftshaus... ist er einer der typischen alten Tempel | `grammar` | Sai giống danh từ tiếng Đức: 'Gemeinschaftshaus' là giống trung (das/es), không dùng 'Der/er'. | Das Hàng Kênh-Gemeinschaftshaus... ist es eines der typischen alten Gemeindehäuser |
| `fr` | 🟠 HIGH | `description, blocks[5,7,8,10,13,14]` | Đình Hàng Kênh | Le Maison communale Hàng Kênh | `grammar` | Sai giống danh từ tiếng Pháp: 'maison' là giống cái (la), không dùng mạo từ giống đực 'Le'. | La Maison communale Hàng Kênh |
| `ja` | 🟠 HIGH | `blocks[11]` | Hệ thống chạm khắc gỗ bên trong là điểm nổi bật của công trình. | 内部の木彫システムはこの建造物の亮点です。 | `mixed_language` | Lẫn từ tiếng Trung giản thể '亮点' (điểm sáng) vào câu tiếng Nhật. | 内部の木彫システムはこの建造物の見どころです。 |
| `de` | 🟡 MEDIUM | `blocks[11]` | Từng bức cốn, đầu dư được chạm trổ công phu | Jede cốn, đầu dư ist kunstvoll mit vielen Drachen- und Phönixmotiven geschnitzt. | `untranslated_term` | Từ tiếng Việt 'cốn, đầu dư' sót giữa câu tiếng Đức không dịch hay chú thích. | Jedes Zwickelfeld (cốn) und jeder Balkenkopf (đầu dư) ist kunstvoll geschnitzt. |
| `de` | 🟡 MEDIUM | `blocks[5]` | thờ Quốc tổ trung hưng Ngô Quyền | der dem Quốc tổ trung hưng Ngô Quyền gewidmet ist | `untranslated_term` | Cụm từ tiếng Việt 'Quốc tổ trung hưng' bị giữ nguyên giữa câu tiếng Đức. | das dem Nationalgründer der Wiederherstellung Ngô Quyền gewidmet ist |
| `en` | 🟡 MEDIUM | `blocks[11]` | kết hợp mái ngói mũi hài với đầu đao cong vút | combined with a roof of fish-scale tiles and curved upcorners | `mistranslation` | 'ngói mũi hài' (shoe-tip tiles) bị dịch sai thành 'fish-scale tiles' (ngói vảy cá). | combined with a roof of shoe-tip tiles and curved eaves |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Nam Hải | Nam Hải Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải Pagoda' \| Chuẩn H1='Nam Hai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[11]` | Từng bức cốn, đầu dư được chạm trổ công phu | Chaque cốn, đầu dư est finement sculpté | `untranslated_term` | Từ tiếng Việt 'cốn, đầu dư' sót giữa câu tiếng Pháp không dịch hay chú thích. | Chaque panneau de ferme (cốn) et console (đầu dư) est finement sculpté |
| `fr` | 🟡 MEDIUM | `blocks[5]` | không gian linh thiêng thờ Quốc tổ trung hưng Ngô Quyền | un espace sacré dédié au Quốc tổ trung hưng Ngô Quyền | `untranslated_term` | Cụm từ tiếng Việt 'Quốc tổ trung hưng' bị giữ nguyên giữa câu tiếng Pháp. | un espace sacré dédié au Père fondateur de la restauration nationale, Ngô Quyền |
| `ja` | 🟡 MEDIUM | `headings[8..10]` | Chùa Phổ Chiếu / Chùa Dư Hàng / Chùa Nam Hải | Phổ Chiếu寺 / Dư Hàng寺 / Nam Hải寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' trong mục địa điểm gần đây. | ポージエウ寺 / ズーハン寺 / ナムハイ寺 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Điểm cuốn hút du khách ở Đình Hàng Kênh là lối kiến trúc kết hợp phong cách thời Hậu Lê và triều Nguyễn. Đình tọa lạc tr | 딘 항껜이 방문객을 끄는 점은 후 레 시대와 응우옌 왕조의 양식을 결합한 건축 방식입니다. 정자는 약 6,000m²의 넓은 부지에 자리 잡고 있으며, 대정, 통무옹 건물, 후궁으로 구성된 공(工)자형 배치를 하고 있 | `hanzi_in_ko` | Lẫn chữ Hán (工) trong văn bản tiếng Hàn. | Chuyển chữ Hán (工) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[8..10]` | Chùa Phổ Chiếu / Chùa Dư Hàng / Chùa Nam Hải | Phổ Chiếu 사찰 / Dư Hàng 사찰 / Nam Hải 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul '사찰'. | 포찌에우 사찰 / 즈항 사찰 / 남하이 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | kết hợp mái ngói mũi hài với đầu đao cong vút | 结合鱼尾瓦屋顶与翘起的飞檐 | `mistranslation` | 'ngói mũi hài' bị dịch sai thành '鱼尾瓦' (ngói đuôi cá). | 结合鞋头瓦屋顶与翘起的飞檐 |
| `zh` | 🟡 MEDIUM | `headings[8..10]` | Chùa Phổ Chiếu / Chùa Dư Hàng / Chùa Nam Hải | Phổ Chiếu寺 / Dư Hàng寺 / Nam Hải寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺'. | 普照寺 / 余杭寺 / 南海寺 |
| `es` | 🔵 LOW | `blocks[10]` | gồm Đại đình, tòa ống muống và Hậu cung | que incluye el Đại đình, el edificio tubular y la Cámara Trasera. | `untranslated_term` | Để sót từ tiếng Việt 'Đại đình' trong câu tiếng Tây Ban Nha. | que incluye el Salón Principal (Đại đình), el edificio de conexión y la Cámara Trasera. |
| `ko` | 🔵 LOW | `blocks[11]` | Từng bức cốn, đầu dư được chạm trổ công phu | 각각의 꼰과 다우즈는 용과 봉황의 여러 도안으로 정교하게 조각되었습니다. | `untranslated_term` | Thuật ngữ kiến trúc 'cốn', 'đầu dư' chỉ phiên âm '꼰', '다우즈' không giải thích nghĩa. | 각 들보 장식과 서까래 받침(꼰과 다우즈)은 용과 봉황 문양으로 정교하게 조각되었습니다. |
| `ko` | 🔵 LOW | `title` | Đình Hàng Kênh - Hải Phòng \| Deep Culture | 딘 항껜 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
