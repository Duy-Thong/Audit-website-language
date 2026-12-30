# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/den-chua-mo`

- **Route:** `/van-hoa/hai-phong/den-chua-mo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/den-chua-mo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__den-chua-mo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-chua-mo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 8 | 0 | 8 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/den-chua-mo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[3], blocks[6], blocks[7]` | tiếng mõ gọi người / sử dụng tiếng mõ làm hiệu lệnh | Historical Legend of the Drum Calling People / used the sound of the drum | `mistranslation` | Dịch sai "tiếng mõ" (wooden fish / wooden clapper) thành "drum" (cái trống). | the Wooden Clapper Calling People / the sound of the wooden clapper |
| `de` | 🟡 MEDIUM | `blocks[11]` | gồm 5 gian tiền đường, 5 gian đại bái và 2 gian hậu cung hình chuôi vồ. | und 5 Joche Tiền đường, 5 Joche Đại bái und 2 Joche Hậu cung in Form eines Pfannenstiels umfasst. | `untranslated_term` | Để sót từ tiếng Việt (Tiền đường, Đại bái, Hậu cung) và dịch "chuôi vồ" thành "Pfannenstiel" (cán chảo). | und 5 Joche der Vorhalle, 5 Joche der Haupthalle und 2 Joche des hinteren Heiligtums in Hammerstielform umfasst. |
| `fr` | 🟡 MEDIUM | `blocks[11]` | gồm 5 gian tiền đường, 5 gian đại bái và 2 gian hậu cung hình chuôi vồ. | comprenant 5 travées de tiền đường, 5 travées de đại bái et 2 travées de hậu cung en forme de manche de poêle. | `untranslated_term` | Để sót từ tiếng Việt (tiền đường, đại bái, hậu cung) và dịch "chuôi vồ" thành "manche de poêle" (cán chảo). | comprenant 5 travées de salle antérieure, 5 de grande salle et 2 de sanctuaire arrière en forme de manche de maillet. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | そして瓢箪型の2間の後宮から成っています。 | `mistranslation` | Dịch sai "hình chuôi vồ" (kiểu kiến trúc chuôi vồ) thành "瓢箪型" (hình quả bầu). | そして木槌の柄型の2間の後宮から成っています。 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | 그리고 초롱 모양의 2칸 후궁으로 구성되어 있습니다. | `mistranslation` | Dịch sai "hình chuôi vồ" thành "초롱 모양" (hình chiếc đèn lồng). | 그리고 망치 자루 모양의 2칸 후궁으로 구성되어 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Quần thể Đền Chùa Mõ là sự kết hợp giữa không gian thờ Phật tại Chùa Mõ và không gian tưởng niệm, thờ Công chúa Quỳnh Tr | 덴 쭈아 모 유적 단지는 쭈아 모의 불교 예배 공간과 덴 모의 꾸인쩐 공주 추모 및 예배 공간이 결합된 곳입니다. 건축물들은 전통 건축의 멋을 지니고 있으며, 그중 덴 모는 ‘전일후정(前一後丁)’ 구조로 되어 있어 | `hanzi_in_ko` | Lẫn chữ Hán (一丁前後) trong văn bản tiếng Hàn. | Chuyển chữ Hán (一丁前後) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | 和2间呈鱼尾形的后宫。 | `mistranslation` | Dịch sai "hình chuôi vồ" thành "鱼尾形" (hình đuôi cá). | 和2间呈木槌柄形的后宫。 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Quần thể Đền Chùa Mõ là sự kết hợp giữa không gian thờ Phật tại Chùa Mõ và không gian tưởng niệm, thờ Công chúa Quỳnh Tr | Mõ庙寺建筑群是Mõ寺供佛空间与Mõ庙纪念、供奉琼珍公主空间的结合。各建筑具有传统建筑风貌，其中Mõ庙采用“前一后丁”布局，包括5间前堂、5间大拜和2间呈鱼尾形的后宫。木构件与瓦顶系统共同营造出遗迹空间的庄严气象。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mõ庙寺建筑群是Mõ寺供佛空间与Mõ庙纪念、供奉琼珍公主空间的结合。各建筑具有传统建筑风貌，其中Mõ庙采用“前一后丁”布局，包括5间前堂、5间大拜和2间呈鱼尾形的后宫。木构件与瓦顶系统共同营造出遗迹空间的庄严气象。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Khu vực thờ tự lưu giữ tượng thờ cùng các đồ thờ truyền thống, trong đó tượng Công chúa Quỳnh Trân được đặt tại hậu cung | 祭祀区域保存着供奉塑像及传统供器，其中琼珍公主塑像安放于后宫。楹联与各类祭祀实物共同营造出庄严空间，与当地民众的信仰和文化生活紧密相连。连同庭院内的绿树景观，Mõ庙寺的建筑为前来参观、上香的民众和游客营造出一片宁静、清幽的空间。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (祭祀区域保存着供奉塑像及传统供器，其中琼珍公主塑像安放于后宫。楹联与各类祭祀实物共同营造出庄严空间，与当地民众的信仰和文化生活紧密相连。连同庭院内的绿树景观，Mõ庙寺的建筑为前来参观、上香的民众和游客营造出一片宁静、清幽的空间。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Quần thể Đền Chùa Mõ – Cổ tích về nàng công chúa triều Trần | Mõ庙寺建筑群——陈朝公主的传说 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mõ庙寺建筑群——陈朝公主的传说) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại xã Nghi Dương, thành phố Hải Phòng. | 位于海防市宜阳县社。 | `mistranslation` | Thêm chữ "县" (huyện) không có trong bản Việt (xã Nghi Dương). | 位于海防市宜阳社。 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Nằm giữa vùng quê yên ả, quần thể Đền Chùa Mõ tọa lạc tại xã Nghi Dương, thành phố Hải Phòng. Đền Chùa Mõ gắn với câu ch | 坐落在宁静乡村之中的Mõ庙寺建筑群位于海防市宜阳县社。Mõ庙寺与陈圣宗之女琼珍公主的故事以及流传数百年的文化印记紧密相连。遗迹群清幽的空间与树龄超过700年的古木棉树共同构成了独特风貌，吸引民众和游客前来参观、瞻拜。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (坐落在宁静乡村之中的Mõ庙寺建筑群位于海防市宜阳县社。Mõ庙寺与陈圣宗之女琼珍公主的故事以及流传数百年的文化印记紧密相连。遗迹群清幽的空间与树龄超过700年的古木棉树共同构成了独特风貌，吸引民众和游客前来参观、瞻拜。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Bước vào khuôn viên Đền Chùa Mõ, cây gạo cổ thụ với thân cây lớn và tán rộng là một trong những điểm nổi bật của di tích | 步入Mõ庙寺的庭院，一棵树干粗壮、树冠宽广的古木棉树是遗迹的亮点之一。相传琼珍公主于1284年种下这棵木棉树，祈愿民众生活富足、稻谷丰盈。历经700余年，木棉树依然生长，成为与Mõ庙景观及故事紧密相连的一部分。2011年，该树被授予“越南遗 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (步入Mõ庙寺的庭院，一棵树干粗壮、树冠宽广的古木棉树是遗迹的亮点之一。相传琼珍公主于1284年种下这棵木棉树，祈愿民众生活富足、稻谷丰盈。历经700余年，木棉树依然生长，成为与Mõ庙景观及故事紧密相连的一部分。2011年，该树被授予“越南遗产树”称号。每逢三月，木棉树绽放出火红的花簇，构成遗迹庭院中引人注目的景观，吸引游客前来参观、瞻拜。) bị giữ nguyên trong... | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `description, headings[2], blocks[4,5,8,9,10,11,12]` | Đền Chùa Mõ / Đền Mõ / Chùa Mõ | Mõ庙寺 / Mõ庙 / Mõ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Mõ) với chữ Hán (庙寺) trong khi title và h1 dùng "莫寺". | 莫庙寺 / 莫庙 / 莫寺 |
| `ko` | 🔵 LOW | `title` | Đền Chùa Mõ - Hải Phòng \| Deep Culture | 덴 쭈아 모 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
