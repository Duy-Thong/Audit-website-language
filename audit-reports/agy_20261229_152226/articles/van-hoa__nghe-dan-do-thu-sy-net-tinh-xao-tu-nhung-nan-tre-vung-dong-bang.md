# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang`

- **Route:** `/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `description` | người dân làng Thủ Sỹ, tỉnh Hưng Yên vẫn gìn giữ nghề đan đó | the people of Thuy Sy Village, Hung Yen... (cùng headings[1..4], blocks[4..20]) | `proper_noun` | Viết sai tên địa danh 'Thủ Sỹ' thành 'Thuy Sy' ở description, headings[1..4] và xuyên suốt blocks[4..20]. | Sửa toàn bộ 'Thuy Sy' thành 'Thu Sy' (hoặc 'Thủ Sỹ'). |
| `ja` | 🟠 HIGH | `blocks[5]` | từ những nguyên liệu quen thuộc như tre, nứa. | 竹やナラなどの身近な材料から魚捕り籠やかごを編む技術を守り続けてきた。 | `mistranslation` | Dịch sai 'nứa' (một loại tre thân mỏng) thành 'ナラ' (cây sồi) ở description và blocks[5,7,10,17]. | Sửa 'ナラ' thành '篠竹' (như đã dùng ở blocks[21]) hoặc 'ヌア竹'. |
| `ko` | 🟠 HIGH | `blocks[5]` | vẫn gìn giữ nghề đan đó, rọ từ những nguyên liệu quen thuộc như tre, nứa. | 대나무와 산죽 같은 익숙한 재료로 그물과 통발을 엮는 일을 지켜왔다. | `mistranslation` | Dịch sai 'đó' (ngư cụ đan bằng tre) thành '그물' (lưới đánh cá) xuyên suốt bài, và ở blocks[21] dịch thành '채반' (cái mẹt/nong). | Thống nhất dịch 'đó' là '통발' (hoặc '대나무 통발') thay cho '그물' và '채반'. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Nghề đan đó Thủ Sỹ là kết quả của quá trình tích lũy kinh nghiệm | トゥイシーの魚籠編みの仕事は、何世代にもわたる労働経験の蓄積 | `proper_noun` | Phiên âm sai tên làng 'Thủ Sỹ' thành 'トゥイシー' (Thuy Sy) thay vì 'トゥシー' như các đoạn trên. | Sửa 'トゥイシー' thành 'トゥシー村'. |
