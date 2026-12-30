# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang`

- **Route:** `/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__khu-du-lich-doi-thong-ban-ang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[2], headings[4], blocks[4], blocks[5], blocks[9], blocks[11]` | người Thái / người Thái trắng | cultura tailandesa / pueblo tailandés blanco | `cultural_term` | Dịch nhầm dân tộc Thái (ở Việt Nam) thành 'tailandés' (người Thái Lan). | etnia thái / pueblo thái blanco |
| `ko` | 🟡 MEDIUM | `blocks[11]` | múa sạp | 사팝 춤 | `mistranslation` | Phiên âm sai lỗi chính tả từ 'múa sạp' thành '사팝 춤'. | 대나무 춤(múa sạp) |
| `ko` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Khu du lịch Đồi Thông Bản Áng | 동이 통 반안 관광지 | `mistranslation` | Phiên âm sai cụm 'Đồi Thông Bản Áng' thành '동이 통 반안' thay vì dịch nghĩa 'Đồi Thông' và thống nhất '반앙' như trong thân bài. | 반앙 소나무 언덕 관광지 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Một nét riêng của Bản Áng là Lễ hội Hết Chá của người Thái trắng, một hình thức sinh hoạt văn hóa tâm linh đã được đưa v | 班昂的一个独特之处是白泰族的“Hết Chá”节，这是一种已被列入国家非物质文化遗产名录的精神文化活动。按照传统，“Hết Chá”是接受巫师、医师治病的人举行感恩仪式的机会，同时感谢天地、祖先和神灵，祈求村寨平安、团结、庄稼丰收。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 班昂的一个独特之处是白泰族的“Hết, Chá”节，这是一种已被列入国家非物质文化遗产名录的精神文化活动。按照传统，“Hết | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Khu du lịch Rừng thông Bản Áng thuộc phường Mộc Sơn, tỉnh Sơn La, nằm trong Khu du lịch quốc gia Mộc Châu. Nơi đây nổi t | 班昂松林旅游区位于山罗省木山坊，属于木州国家旅游区。这里以木州高原特有的景观闻名，同时也是白泰族社区的居住空间，保留了许多传统文化特色，如高脚屋、织锦工艺、圈舞以及至今仍得以传承的“Hết Chá”节。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 班昂松林旅游区位于山罗省木山坊，属于木州国家旅游区。这里以木州高原特有的景观闻名，同时也是白泰族社区的居住空间，保留了许多传统文化特色，如高脚屋、织锦工艺、圈舞以及至今仍得以传承的“Hết | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Lễ Hết Chá và đời sống người Thái trắng Bản Áng | “Hết Chá”节与班昂白泰族的生活 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Hết | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
