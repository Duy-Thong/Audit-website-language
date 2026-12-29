# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-thanh-luong`

- **Route:** `/van-hoa/dong-nai/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 9 | 1 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `untranslated_term` | Sót động từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh (cũng lặp lại ở blocks[15]). | Sửa thành 'Nguyễn Hữu Cảnh Temple'. |
| `fr` | 🟠 HIGH | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai, là một trong những ngôi chùa cổ tại Biên Hòa... | Le Vieux Pagode Thanh Lương est situé dans le quartier Biên Hoà... et est l'un des anciens pagodes de Biên Hòa... | `grammar` | Sai giống danh từ 'pagode' (giống cái) xuyên suốt các đoạn blocks[5,7,8,10,11,12]: 'Le Vieux Pagode', 'est situé', 'l'un des anciens pagodes', 'fondé', 'lié', 'du pagode'. | Đổi toàn bộ về giống cái: 'La Vieille Pagode', 'située', 'l'une des anciennes pagodes', 'fondée', 'liée', 'de la pagode'. |
| `fr` | 🟠 HIGH | `description` | Thanh Lương Cổ Tự là một trong những ngôi chùa cổ kính bậc nhất Biên Hòa với niên đại từ năm 1684. | Le Vieux Pagode Thanh Lương est l'un des plus anciens pagodes de Biên Hòa, datant de 1684. | `grammar` | Sai giống danh từ: 'pagode' là giống cái (la pagode), nhưng dùng mạo từ và tính từ giống đực ('Le Vieux Pagode', 'l'un des plus anciens pagodes', 'Situé', 'le pagode'). | Sửa thành 'La Vieille Pagode Thanh Lương est l'une des plus anciennes pagodes de Biên Hòa... Située... la pagode...'. |
| `fr` | 🟠 HIGH | `headings[2]` | Chùa Thanh Lương – Dấu ấn ngôi cổ tự hơn ba thế kỷ ở Biên Hòa | Pagode Thanh Lương – Empreinte d'un vieux pagode de plus de trois siècles à Biên Hòa | `grammar` | Sai giống danh từ 'pagode' (giống cái): dùng 'un vieux pagode' (cũng lặp lại ở blocks[4]). | Sửa thành 'd'une vieille pagode'. |
| `ja` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và trộn Latin có dấu với chữ Hán '祠' (cũng lặp lại ở blocks[15]). | Sửa thành 'グエン・フー・カイン廟' hoặc '阮有鏡祠'. |
| `ko` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và tên riêng chưa phiên âm trong tiếng Hàn (cũng lặp lại ở blocks[15]). | Sửa thành '응우옌 흐우 까인 사당'. |
| `zh` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và trộn Latin có dấu với chữ Hán '庙' (cũng lặp lại ở blocks[15]). | Dịch sang Hán tự '阮有镜庙'. |
| `es` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Sửa thành 'オン寺（七府古廟）'. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Chùa Đại Giác | Đại Giác寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[17]). | Sửa thành 'ダイギアック寺' hoặc '大覚寺'. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Trải qua nhiều lần tu sửa, diện mạo hiện nay của chùa được bổ sung thêm một số hạng mục mới. Đợt tu sửa mặt tiền năm 199 | 여러 차례 수리를 거치면서 사원의 현재 모습에는 새로운 항목이 추가되었습니다. 1990년 정면 수리로 도자기 장식 세부가 있는 3칸 건축이 만들어졌으며, 여기에는 린, 연꽃 봉오리, 비엔호아 도자기로 만든 일월(日– | `hanzi_in_ko` | Lẫn chữ Hán (日月) trong văn bản tiếng Hàn. | Chuyển chữ Hán (日月) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thất, Phủ, Cổ, Miếu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông - Thất Phủ Cổ Miếu' \| Thực tế='Ông - Thất Phủ Cổ Miếu 사찰' \| Chuẩn H1='오공사 - 칠부고묘' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Giác | Đại Giác 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Giác' \| Thực tế='Đại Giác 사찰' \| Chuẩn H1='다이각 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai... | 타인르엉 고사는 동나이성 비엔호아坊에 위치하며... | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. | Sửa '비엔호아坊' thành '비엔호아 동' hoặc '비엔호아 방'. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Trong lịch sử vùng đất này, danh tướng Trần Thượng Xuyên là nhân vật có vai trò quan trọng trong việc dẫn nhóm lưu dân n | 이 지역의 역사에서 명장 쩐트엉쑤옌은 17세기 말부터 화교 유민 집단을 이끌고 동나이 지역을 개간하고 발전시키는 데 중요한 역할을 한 인물입니다. 타인르엉 고사는 한때 명장 쩐트엉쑤옌의 위패를 보관했습니다. 쩐(Tr | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (쩐(Trần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Dịch sang Hán tự '关帝庙 - 七府古庙'. |
| `zh` | 🟡 MEDIUM | `headings[9]` | Chùa Đại Giác | Đại Giác寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[17]). | Dịch sang Hán tự '大觉寺'. |
| `ja` | 🔵 LOW | `title` | Chùa Thanh Lương - Đồng Nai \| Deep Culture | タインレオン寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Thanh Lương - Đồng Nai \| Deep Culture | 타인르엉 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
