# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/den-duom`

- **Route:** `/van-hoa/thai-nguyen/den-duom`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/den-duom
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__den-duom.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/den-duom | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/den-duom | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/den-duom | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu伝統工芸村 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Nhật '伝統工芸村' ở mục địa điểm gần đây (lặp lại ở blocks[22]). | バイン・チュン・ボー・ダウの伝統工芸村 |
| `ko` | 🟠 HIGH | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu 공예 마을 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Hàn '공예 마을' ở mục địa điểm gần đây (lặp lại ở blocks[22]). | 보더우 전통 반쯩 공예 마을 |
| `zh` | 🟠 HIGH | `headings[10]` | Chùa Hang | hang寺 | `mixed_language` | Sót chữ tiếng Việt viết thường 'hang' ghép với '寺' ở mục địa điểm gần đây (lặp lại ở blocks[28]). | 洞寺 |
| `zh` | 🟠 HIGH | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu工艺村 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Trung '工艺村' ở mục địa điểm gần đây (lặp lại ở blocks[22]). | 婆豆粽传统手工艺村 |
| `de` | 🟡 MEDIUM | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | Làng nghề truyền thống bánh chưng Bờ Đậu | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Đức (lặp lại ở blocks[22], tương tự headings[5] và headings[6]). | Traditionelles Handwerksdorf für Bánh chưng Bờ Đậu |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | truyền thống bánh chưng Bờ Đậu Craft Village | `mixed_language` | Sót cụm tiếng Việt có dấu viết thường 'truyền thống bánh chưng Bờ Đậu' ghép với 'Craft Village' (lặp lại ở blocks[22]). | Bờ Đậu Traditional Bánh Chưng Craft Village |
| `en` | 🟡 MEDIUM | `headings[5]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Anh (lặp lại ở blocks[23], tương tự headings[6] 'Di tích Nhà tù Chợ Chu'). | July 27 Historical Site |
| `es` | 🟡 MEDIUM | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | Làng nghề truyền thống bánh chưng Bờ Đậu | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha (lặp lại ở blocks[22], tương tự headings[5] và headings[6]). | Aldea artesanal tradicional de bánh chưng Bờ Đậu |
| `fr` | 🟡 MEDIUM | `blocks[10]` | một số vị trí thờ tự chỉ có cây hương hoặc bát hương. | certains emplacements de culte ne comportaient qu'un bâton d'encens ou un bol d'encens. | `mistranslation` | Dịch sai thuật ngữ văn hóa: 'cây hương' (bàn thờ/cột hương ngoài trời) bị dịch thành 'bâton d'encens' (nén nhang/que hương). | un autel à encens extérieur ou un brûle-encens |
| `fr` | 🟡 MEDIUM | `headings[4]` | Làng nghề truyền thống bánh chưng Bờ Đậu | Làng nghề truyền thống bánh chưng Bờ Đậu | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Pháp (lặp lại ở blocks[22], tương tự headings[5] và headings[6]). | Village artisanal traditionnel du bánh chưng de Bờ Đậu |
| `ja` | 🟡 MEDIUM | `blocks[12]` | nếu tính thêm Đền Trình, Ao Chuông Lăn, Giếng Dội và Đền Khuân | ディン寺、アオ・チュオン・ラン、ザン・ゾイ、クアン寺を加えると | `wrong_place_name` | Phiên âm sai tên địa danh: 'Đền Trình' thành 'ディン寺' (nhầm Đền/Đình), 'Giếng Dội' thành 'ザン・ゾイ', 'Đền Khuân' thành 'クアン寺'. | チン祠、アオ・チュオン・ラン、ジエン・ゾイ、クアン祠 |
| `ja` | 🟡 MEDIUM | `headings[5]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Nhật (lặp lại ở blocks[23], tương tự headings[6] 'Di tích Nhà tù Chợ Chu'). | 7月27日遺跡地区 |
| `ko` | 🟡 MEDIUM | `headings[5]` | Khu Di tích 27-7 | Khu Di tích 27-7 | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Hàn (lặp lại ở blocks[23], tương tự headings[6] 'Di tích Nhà tù Chợ Chu'). | 7월 27일 유적지 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | nếu tính thêm Đền Trình, Ao Chuông Lăn, Giếng Dội và Đền Khuân | 若加上呈祠、Ao Chuông Lăn、Giếng Dội和Khuân祠 | `mixed_language` | Sót các tên riêng tiếng Việt có dấu giữa câu tiếng Trung, đặc biệt 'Khuân祠' trộn trực tiếp Latin có dấu và chữ Hán. | 若加上呈祠、滚钟塘（Ao Chuông Lăn）、回声井（Giếng Dội）和宽祠（Đền Khuân） |
