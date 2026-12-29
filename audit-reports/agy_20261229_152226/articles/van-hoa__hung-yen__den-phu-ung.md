# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-phu-ung`

- **Route:** `/van-hoa/hung-yen/den-phu-ung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-phu-ung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-phu-ung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-phu-ung | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-phu-ung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-phu-ung | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-phu-ung | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-phu-ung | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-phu-ung | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-phu-ung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | thờ Điện súy Thượng tướng quân Phạm Ngũ Lão | 전위상장군 팜응우라오를 모시는 웅장한 유적군으로 | `mistranslation` | 'Điện súy' (殿帥) bị dịch nhầm thành '전위' (tiền vệ / 前衛). Lỗi tương tự lặp lại ở blocks[4]. | Sửa '전위상장군' thành '전수상장군' (殿帥上將軍). |
| `zh` | 🟠 HIGH | `blocks[4]` | thôn Phù Ủng (nay thuộc xã Phạm Ngũ Lão, huyện Ân Thi). | 扶拥村（今属恩施县范文老社）的神圣土地上。 | `wrong_name` | Tên xã 'Phạm Ngũ Lão' bị dịch sai thành '范文老社' (Phạm Văn Lão). | Sửa thành '范五老社'. |
| `zh` | 🟠 HIGH | `blocks[7]` | và lăng Quốc công Vũ Hồng Lượng được tạc hoàn toàn bằng đá xanh nguyên khối | 和国公武红利陵，后者完全由整块青石雕刻而成 | `wrong_name` | Tên nhân vật lịch sử 'Vũ Hồng Lượng' bị dịch sai thành '武红利' (Vũ Hồng Lợi). | Sửa thành '武红亮陵'. |
| `de` | 🟡 MEDIUM | `blocks[4]` | Thượng tướng quân Phạm Ngũ Lão... chống quân Nguyên – Mông thế kỷ XIII | dem Thượng tướng quân Phạm Ngũ Lão... gegen die Nguyên-Mông-Armeen im 13. Jahrhundert | `untranslated_term` | Chức danh 'Thượng tướng quân' và tên 'Nguyên-Mông' bị để nguyên tiếng Việt. | Dịch thành 'Großgeneral Phạm Ngũ Lão' và 'Yuan-Mongolen-Armeen'. |
| `de` | 🟡 MEDIUM | `blocks[8]` | như: tế đại quan... như vật cù, múa rồng... | wie: tế đại quan... wie vật cù, Drachentanz... | `untranslated_term` | Thuật ngữ 'tế đại quan' và 'vật cù' bị để nguyên tiếng Việt không giải thích. | Dịch hoặc chú thích nghĩa tiếng Đức cho 'tế đại quan' và 'vật cù'. |
| `de` | 🟡 MEDIUM | `description` | thờ Điện súy Thượng tướng quân Phạm Ngũ Lão | der dem General Điện súy Thượng tướng quân Phạm Ngũ Lão gewidmet ist | `untranslated_term` | Danh hiệu 'Điện súy Thượng tướng quân' bị để nguyên tiếng Việt giữa câu tiếng Đức. | Dịch sang tiếng Đức, ví dụ 'dem Oberbefehlshaber General Phạm Ngũ Lão'. |
| `en` | 🟡 MEDIUM | `blocks[4]` | Thượng tướng quân Phạm Ngũ Lão (1255 – 1320)... kháng chiến chống quân Nguyên – Mông thế kỷ XIII | Thượng tướng quân Phạm Ngũ Lão (1255 – 1320)... resistance war against the Nguyên – Mông invaders | `untranslated_term` | Chức danh 'Thượng tướng quân' và tên lịch sử 'Nguyên – Mông' bị sót nguyên tiếng Việt. | Dịch thành 'Grand General Phạm Ngũ Lão' và 'Yuan-Mongol invaders'. |
| `en` | 🟡 MEDIUM | `blocks[8]` | nhiều nghi thức cổ như: tế đại quan, rước kiệu... trò chơi dân gian... như vật cù, múa rồng... | many ancient rituals such as: tế đại quan... folk games... such as vật cù, dragon dance... | `untranslated_term` | Thuật ngữ nghi lễ 'tế đại quan' và trò chơi 'vật cù' bị bỏ nguyên tiếng Việt giữa câu tiếng Anh. | Dịch hoặc giải thích ngắn gọn (ví dụ 'grand mandarin ritual', 'traditional ball-wrestling game (vật cù)'). |
| `en` | 🟡 MEDIUM | `description` | Là quần thể di tích hoành tráng thờ Điện súy Thượng tướng quân Phạm Ngũ Lão... | It is a grand complex of relics dedicated to Điện súy Thượng tướng quân Phạm Ngũ Lão... | `untranslated_term` | Danh hiệu tiếng Việt 'Điện súy Thượng tướng quân' bị để nguyên giữa câu tiếng Anh. | Dịch sang tiếng Anh, ví dụ 'Commander-in-Chief Grand General Phạm Ngũ Lão'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | như: tế đại quan... như vật cù, múa rồng... | como: la ceremonia de tế đại quan... como el vật cù, la danza del dragón... | `untranslated_term` | Thuật ngữ 'tế đại quan' và 'vật cù' bị để nguyên tiếng Việt không giải thích. | Dịch hoặc chú thích ngắn gọn sang tiếng Tây Ban Nha. |
| `fr` | 🟡 MEDIUM | `blocks[4]` | Thượng tướng quân Phạm Ngũ Lão... chống quân Nguyên – Mông thế kỷ XIII | le Thượng tướng quân Phạm Ngũ Lão... contre les armées Nguyên – Mông au XIIIe siècle | `untranslated_term` | Chức danh 'Thượng tướng quân' và tên 'Nguyên – Mông' bị để nguyên tiếng Việt. | Dịch thành 'grand général Phạm Ngũ Lão' và 'armées Yuan-Mongoles'. |
| `fr` | 🟡 MEDIUM | `blocks[8]` | tế đại quan, rước kiệu Công chúa Tĩnh Huệ... như vật cù, múa rồng... | le tế đại quan, la procession de la palanquin de la princesse Tĩnh Huệ... comme le vật cù | `grammar_error` | Sai giống danh từ tiếng Pháp ('palanquin' là giống đực, dùng 'la palanquin' là sai); đồng thời sót 'tế đại quan', 'vật cù'. | Sửa thành 'du palanquin' và dịch/giải thích 'tế đại quan', 'vật cù'. |
| `fr` | 🟡 MEDIUM | `description` | thờ Điện súy Thượng tướng quân Phạm Ngũ Lão | dédié au général Điện súy Thượng tướng quân Phạm Ngũ Lão | `untranslated_term` | Danh hiệu tiếng Việt 'Điện súy Thượng tướng quân' bị giữ nguyên giữa câu tiếng Pháp. | Dịch sang tiếng Pháp, ví dụ 'au grand général Phạm Ngũ Lão'. |
| `ja` | 🟡 MEDIUM | `blocks[8]` | các trò chơi dân gian mang đậm tinh thần thượng võ... như vật cù, múa rồng... | 尚武精神を色濃く持つ民俗ゲーム（玉蹴り、龍舞など）が行われます。 | `cultural_mistranslation` | 'vật cù' là trò chơi vật/cướp cầu gỗ truyền thống, dịch thành '玉蹴り' (đá bóng) là sai bản chất. | Dịch sát nghĩa là '球奪い相撲（ヴァット・クー）' hoặc giải thích là trò chơi vật cầu truyền thống. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | như vật cù, múa rồng... | 민속 놀이인 쭈 꾸(공 차기), 용춤 등이 펼쳐집니다. | `cultural_mistranslation` | 'vật cù' bị phiên âm sai thành '쭈 꾸' và chú thích sai là '공 차기' (đá bóng). | Sửa thành '벗 꾸(전통 공 쟁탈 씨름)' cho đúng tinh thần thượng võ của trò chơi. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | như vật cù, múa rồng... | 民间游戏，如：推球、舞龙等。 | `cultural_mistranslation` | 'vật cù' là trò chơi vật/cướp cầu gỗ, dịch là '推球' (đẩy bóng) không đúng nghĩa. | Dịch thành '抢球' hoặc '传统摔跤抢球'. |
| `en` | 🔵 LOW | `blocks[6]` | 5 gian Tiền tế rộng rãi và tòa Hậu cung được làm theo kiểu "chồng diêm hai tầng tám mái". | spacious 5-bay Tiền tế and a Hậu cung built in the "chồng diêm two-story eight-roof" style. | `untranslated_term` | Các thuật ngữ kiến trúc 'Tiền tế', 'Hậu cung', 'chồng diêm' để nguyên tiếng Việt không kèm giải thích. | Dịch hoặc chú thích rõ: 'Front Ceremonial Hall (Tiền tế)', 'Rear Sanctuary (Hậu cung)', 'tiered'. |
