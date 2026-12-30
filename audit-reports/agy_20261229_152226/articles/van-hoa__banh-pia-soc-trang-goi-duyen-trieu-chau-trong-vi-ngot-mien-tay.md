# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay`

- **Route:** `/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟡 MEDIUM | 10 | 0 | 10 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/banh-pia-soc-trang-goi-duyen-trieu-chau-trong-vi-ngot-mien-tay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[9]` | bánh được mang ra bán ở tiệm tạp hóa, quán nước, chợ quê | 이후 과자는 잡화점, 물집, 시골 시장에서 팔리게 되었다 | `mistranslated` | Dịch máy 'quán nước' thành '물집' (mụn nước). | 이후 과자는 잡화점, 찻집, 시골 시장에서 팔리게 되었다 |
| `de` | 🟡 MEDIUM | `headings[1]` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây | Bánh pía Sóc Trăng: Das Bündnis von Triều Châu in der Süße des Mekong-Deltas | `mistranslated` | Dịch nhầm 'gói duyên' thành 'Bündnis' (liên minh). | Bánh pía Sóc Trăng: Der Charme von Triều Châu in der Süße des Mekong-Deltas |
| `fr` | 🟡 MEDIUM | `headings[1]` | Bánh pía Sóc Trăng: Gói duyên Triều Châu trong vị ngọt miền Tây | Bánh pía Sóc Trăng : Un gage d'amour Triều Châu dans la douceur de l'Ouest | `mistranslated` | Dịch nhầm 'gói duyên' thành 'gage d'amour' (tín vật tình yêu). | Bánh pía Sóc Trăng : Le charme Triều Châu dans la douceur du Delta |
| `ko` | 🟡 MEDIUM | `blocks[27]` | blocks[27] | 여러 차례 맛이 바뀌었음에도 피아(Pía)는 특유의 얇은 껍질과 함께 납작한 둥근 모양을 유지하고 있다. 연한 노란색 떡 표면에 찍힌 붉은 도장은 Sóc Trăng의 화교 전통 제과업과 연결된 Vũng Thơm 지방 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng의, Vũng, Thơm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Trước đây, nghề làm bánh pía tập trung tại các xã Phú Tâm, Thuận Hòa và An Hiệp, huyện Châu Thành, tỉnh Sóc Trăng. Từ ng | Vũng Thơm——Sóc Trăng潮州月饼制作技艺的摇篮。（来源：互联网） | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vũng, Thơm——Sóc, Trăng潮州月饼制作技艺的摇篮。（来源：互联网) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Bí quyết tạo nên lớp vỏ nhiều tầng | 过去，潮州月饼制作集中在Sóc Trăng省Châu Thành县的Phú Tâm、Thuận Hòa和An Hiệp等乡。自2025年7月1日起，经过行政区划调整，这些地区隶属于Cần Thơ市Phú Tâm、Thuận Hòa和An N | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng省Châu, Tâm、Thuận, Hiệp等乡。自2025年7月1日起，经过行政区划调整，这些地区隶属于Cần, Thơ市Phú, Tâm、Thuận) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Đậu xanh, sầu riêng và trứng làm nên hương vị đặc trưng của bánh pía Sóc Trăng. (Nguồn: Internet) | 过去Vũng Thơm的潮州月饼馅料有用绿豆制作的，也有用肥肉糖渍的，还有用芋头的。后来，制饼人将榴莲——这种带有南部果园特有香气的果实——加入馅料。绿豆的甜、榴莲的香浓，与咸蛋黄的一丝咸味交融，造就了如今Sóc Trăng潮州月饼熟悉的风 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (过去Vũng, Thơm的潮州月饼馅料有用绿豆制作的，也有用肥肉糖渍的，还有用芋头的。后来，制饼人将榴莲——这种带有南部果园特有香气的果实——加入馅料。绿豆的甜、榴莲的香浓，与咸蛋黄的一丝咸味交融，造就了如今Sóc, Trăng潮州月饼熟悉的风味。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Trong công đoạn gói bánh, người thợ đặt viên nhân vào giữa miếng bột đã cán mỏng, khéo léo túm mép, miết kín rồi ấn nhẹ | 绿豆、榴莲和鸡蛋造就了Sóc Trăng潮州月饼的独特风味。（来源：互联网） | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng潮州月饼的独特风味。（来源：互联网) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Hương vị bánh pía trong những phút giây sum họp gia đình. (Nguồn: Internet) | 在饼炉还按季节生产的年代，想品尝潮州月饼，许多人必须等到中秋节或春节。因此，在不少Sóc Trăng人的记忆中，潮州月饼的风味与家人围坐在饼糖果盘旁、一起喝茶聊天的日子紧密相连。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng人的记忆中，潮州月饼的风味与家人围坐在饼糖果盘旁、一起喝茶聊天的日子紧密相连。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[27]` | blocks[27] | 历经多次口味变化，皮亚饼仍保持着扁圆的形状和特有的薄如蝉翼的外皮。淡黄色饼面上印着的红色印章，依然是辨认Vũng Thơm地方特产糕点的熟悉标志，与朔庄华人的传统制饼技艺紧密相连。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (历经多次口味变化，皮亚饼仍保持着扁圆的形状和特有的薄如蝉翼的外皮。淡黄色饼面上印着的红色印章，依然是辨认Vũng, Thơm地方特产糕点的熟悉标志，与朔庄华人的传统制饼技艺紧密相连。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Bánh pía Sóc Trăng thơm nồng vị sầu riêng, béo bùi nhân đậu xanh trứng muối. (Nguồn: Internet) | 源自潮州人的中秋月饼，潮州月饼随着到南部安家立业的家庭传入，逐渐成为Sóc Trăng地区熟悉的糕点。历经数代，这饼承载着文化交融、传统制饼技艺和西部潮州人社群习俗的印记。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng地区熟悉的糕点。历经数代，这饼承载着文化交融、传统制饼技艺和西部潮州人社群习俗的印记。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[6]` | Từ bánh trung thu Triều Châu đến miền Tây | Sóc Trăng潮州月饼散发着浓郁的榴莲香，绿豆咸蛋黄馅料饱满酥香。（来源：互联网） | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng潮州月饼散发着浓郁的榴莲香，绿豆咸蛋黄馅料饱满酥香。（来源：互联网) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Ban đầu, người Hoa chủ yếu làm bánh để dùng trong gia đình vào dịp rằm tháng Tám và những ngày lễ, Tết. Về sau, bánh đượ | 在潮州话中，pía意为饼。Sóc Trăng潮州月饼原本源自潮州人（又称Tiều人）的中秋月饼。随着华人家庭到南部安家立业，这种饼逐渐融入西部居民的生活。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Trăng潮州月饼原本源自潮州人（又称Tiều人）的中秋月饼。随着华人家庭到南部安家立业，这种饼逐渐融入西部居民的生活。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Vũng Thơm - cái nôi của nghề làm bánh pía Sóc Trăng. (Nguồn: Internet) | 起初，华人主要在家中制作月饼，供八月十五和节日、春节时食用。后来，月饼被拿到杂货店、茶摊和乡村集市上售卖。在Vũng Thơm——被视为Sóc Trăng潮州月饼制作技艺的摇篮，许多饼炉相继诞生，涌现出Công Lập Thành、Thuậ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (起初，华人主要在家中制作月饼，供八月十五和节日、春节时食用。后来，月饼被拿到杂货店、茶摊和乡村集市上售卖。在Vũng, Thơm——被视为Sóc, Trăng潮州月饼制作技艺的摇篮，许多饼炉相继诞生，涌现出Công, Lập, Thành、Thuận, Thành、Mỹ, Hiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
