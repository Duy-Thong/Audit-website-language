# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan`

- **Route:** `/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan - Huế | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 - フエ | `wrong_name` | Phiên âm sai tên đường "Mai Thúc Loan" thành "マイルアン・トゥック・ロアン" (thừa âm "ルアン"), lặp lại ở description, h1, headings[0] và các blocks. | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 - フエ |
| `de` | 🟡 MEDIUM | `blocks[7]` | trở thành một phần quan trọng trong ký ức thời niên thiếu của Người. | wurden ein wichtiger Teil der Jugenderinnerungen des Menschen. | `mistranslation` | Dịch máy đại từ tôn kính "Người" (chỉ Chủ tịch Hồ Chí Minh) thành "des Menschen" (của con người), tương tự ở blocks[11]. | wurden ein wichtiger Teil seiner Jugenderinnerungen. |
| `en` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình Museum | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Anh (tương tự ở blocks[17]). | Museum of Royal Antiquities |
| `fr` | 🟡 MEDIUM | `blocks[7]` | trở thành một phần quan trọng trong ký ức thời niên thiếu của Người. | sont devenues une partie importante des souvenirs de jeunesse de l'homme. | `mistranslation` | Dịch máy đại từ tôn kính "Người" (chỉ Chủ tịch Hồ Chí Minh) thành "l'homme" (người đàn ông), tương tự ở blocks[11]. | sont devenues une partie importante de ses souvenirs de jeunesse. |
| `ja` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物館 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Nhật (tương tự ở blocks[17]). | 宮廷古物博物館 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phú Xuân, thành phố Huế | 후에시 푸쑤언坊 | `mixed_script` | Trộn chữ Hán "坊" vào giữa câu tiếng Hàn. | 후에시 푸쑤언방 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình 박물관 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Hàn (tương tự ở blocks[17]). | 황실 고물 박물관 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物馆 | `untranslated_fragment` | Cụm từ tiếng Việt "Cổ vật Cung đình" bị sót chưa dịch sang tiếng Trung (tương tự ở blocks[17]). | 宫廷古物博物馆 |
