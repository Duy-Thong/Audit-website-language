# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan`

- **Route:** `/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | 🟢 OK | 0 | 0 | 0 | 0 |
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
| `fr` | 🟡 MEDIUM | `blocks[7]` | trở thành một phần quan trọng trong ký ức thời niên thiếu của Người. | sont devenues une partie importante des souvenirs de jeunesse de l'homme. | `mistranslation` | Dịch máy đại từ tôn kính "Người" (chỉ Chủ tịch Hồ Chí Minh) thành "l'homme" (người đàn ông), tương tự ở blocks[11]. | sont devenues une partie importante de ses souvenirs de jeunesse. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Ngày 2/2/1993, Nhà lưu niệm tại đường Mai Thúc Loan được Bộ Văn hóa – Thông tin xếp hạng Di tích lịch sử cấp quốc gia th | 1993年2月2日、マイルアン・トゥック・ロアン通りの記念館は、文化情報省により決定番号74/VH-QĐに基づき国家歴史遺跡に認定されました。2020年12月31日、この場所はズオン・ノー村にあるホー・チ・ミン主席の少年時代の記念館、ズオン | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1993年2月2日、マイルアン・トゥック・ロアン通りの記念館は、文化情報省により決定番号74/VH-QĐに基づき国家歴史遺跡に認定されました。2020年12月31日、この場所はズオン・ノー村にあるホー・チ・ミン主席の少年時代の記念館、ズオン・ノー村の村の亭、および国学場跡と共に、フエ省のホー・チ・ミン主席記念遺跡システムを構成し、首相により決定番号... | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Ngày 2/2/1993, Nhà lưu niệm tại đường Mai Thúc Loan được Bộ Văn hóa – Thông tin xếp hạng Di tích lịch sử cấp quốc gia th | 1993년 2월 2일, 마이 투옥 로안 거리의 기념관은 문화정보부의 결정 제74/VH-QĐ에 따라 국가급 역사 유적으로 지정되었습니다. 2020년 12월 31일, 이 장소는 즈엉녹 마을에 있는 호찌민 주석의 소년 시 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 제74/VH-QĐ에 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phú Xuân, thành phố Huế | 후에시 푸쑤언坊 | `mixed_script` | Trộn chữ Hán "坊" vào giữa câu tiếng Hàn. | 후에시 푸쑤언방 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Ngày 2/2/1993, Nhà lưu niệm tại đường Mai Thúc Loan được Bộ Văn hóa – Thông tin xếp hạng Di tích lịch sử cấp quốc gia th | 1993年2月2日，梅蜀鸾街纪念馆根据第74/VH-QĐ号决定被文化—信息部列为国家级历史遗迹。2020年12月31日，该地点与杨弩村胡志明主席少年时期纪念馆、杨弩村亭以及国学场地点共同组成承天顺化胡志明主席纪念遗迹系统，并根据政府总理第2 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 1993年2月2日，梅蜀鸾街纪念馆根据第74/VH-QĐ号决定被文化—信息部列为国家级历史遗迹。2020年12月31日，该地点与杨弩村胡志明主席少年时期纪念馆、杨弩村亭以及国学场地点共同组成承天顺化胡志明主席纪念遗迹系统，并根据政府总理第号决定被列为国家级特别历史遗迹。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
