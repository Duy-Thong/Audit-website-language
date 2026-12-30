# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam`

- **Route:** `/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__bao-tang-van-hoa-cac-dan-toc-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4,6,16,18]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Vietnam Museum of Ethnology | `wrong_entity_name` | 'Vietnam Museum of Ethnology' là tên của Bảo tàng Dân tộc học Việt Nam (tại Hà Nội), gây nhầm lẫn nghiêm trọng với Bảo tàng Văn hóa các Dân tộc Việt Nam (tại Thái Nguyên). | Museum of Cultures of Vietnam's Ethnic Groups |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Đức. | Pagode Ông (Hồng Long Tự); Höhlenpagode; Nationale Gedenkstätte für 60 gefallene Freiwillige der Kompanie 915, Abt. 91 Bắc Thái |
| `en` | 🟡 MEDIUM | `headings[6], blocks[23]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Tên địa điểm liên quan bị để nguyên tiếng Việt, chưa dịch sang tiếng Anh. | National Historical Relic Site of 60 Fallen Youth Volunteers of Company 915, Unit 91 Bắc Thái |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Tây Ban Nha. | Pagoda Ông (Hồng Long Tự); Pagoda de la Cueva; Sitio histórico nacional de los 60 mártires de la Compañía 915, Unidad 91 Bắc Thái |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Chùa Ông(Hồng Long Tự); Chùa Hang; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Pháp. | Pagode Ông (Hồng Long Tự); Pagode de la Grotte; Site national des 60 martyrs de la Compagnie 915, Détachement 91 Bắc Thái |
| `ja` | 🟡 MEDIUM | `headings[4,6], blocks[21,23]` | Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Ông寺; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | 'Ông寺' trộn chữ Latin có dấu với Kanji; mục 60 liệt sĩ TNXP bị để nguyên tiếng Việt chưa dịch. | オン寺（紅龍寺）; 国家歴史遺跡バクタイ第91隊第915中隊60烈士記念地区 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | với cây đa, giếng nước và mái đình | 뽕나무, 우물, 정자 지붕이 있는 | `mistranslation` | 'cây đa' (banyan tree) bị dịch nhầm thành '뽕나무' (cây dâu tằm). | 반얀나무, 우물, 정자 지붕이 있는 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phan Đình Phùng, tỉnh Thái Nguyên | 타이응우옌성 판딘풍坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì dịch sang Hangul. | 타이응우옌성 판딘풍동 |
| `ko` | 🟡 MEDIUM | `headings[4,6], blocks[21,23]` | Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Ông 사찰; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | 'Ông 사찰' trộn chữ Latin có dấu với Hangul; mục 60 liệt sĩ TNXP bị để nguyên tiếng Việt chưa dịch. | 옹 사찰; 제915대대 박타이 91부대 청년돌격대 60열사 국가역사유적지 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | từ nhà rông Tây Nguyên đến những dấu ấn văn hóa của các cộng đồng Nam Đảo | 从西原的 communal house（nhà rông）到南岛语系共同体的文化印记 | `mixed_language` | Lọt cụm từ tiếng Anh 'communal house' vào giữa câu tiếng Trung. | 从西原的公共高脚屋（nhà rông）到南岛语系共同体的文化印记 |
| `zh` | 🟡 MEDIUM | `headings[4,6], blocks[21,23]` | Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Ông寺; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | 'Ông寺' trộn chữ Latin có dấu với chữ Hán; mục 60 liệt sĩ TNXP bị để nguyên tiếng Việt chưa dịch. | 翁寺; 国家历史遗迹：北太91队915连60名青年突击队烈士纪念地 |
| `es` | 🔵 LOW | `blocks[9,10]` | từ vùng đồng bằng, trung du đến miền núi / vùng đồng bằng và trung du Bắc Bộ | desde las llanuras y el midland hasta las montañas / región de llanura y midland del Norte | `mixed_language` | Dùng từ tiếng Anh 'midland' trong văn bản tiếng Tây Ban Nha. | tierras medias (hoặc región intermedia) |
| `ja` | 🔵 LOW | `blocks[4,7,8,9,10,12,13,14,15,17,18]` | hiện vật | 資料品 | `unnatural_terminology` | '資料品' không phải từ tiếng Nhật tự nhiên cho 'hiện vật' bảo tàng. | 展示品 hoặc 遺物 / 収蔵品 |
| `zh` | 🔵 LOW | `blocks[12]` | như hát then, đàn tính, múa dân gian | 如 then 唱、tính 琴、民间舞蹈 | `untranslated_term` | 'then' và 'tính' để chữ Latin không dấu giữa câu tiếng Trung. | 如天唱（hát then）、丁琴（đàn tính）、民间舞蹈 |
