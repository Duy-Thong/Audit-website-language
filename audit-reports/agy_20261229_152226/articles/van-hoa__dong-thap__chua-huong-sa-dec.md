# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-huong-sa-dec`

- **Route:** `/van-hoa/dong-thap/chua-huong-sa-dec`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-huong-sa-dec
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-huong-sa-dec.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-huong-sa-dec | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-huong-sa-dec | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-huong-sa-dec | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-huong-sa-dec | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `headings[4]` | Chiếc mõ cổ và những bản kinh khắc gỗ năm 1919 | Le bol de bois ancien et les planches d'impression de sutras gravées sur bois de 1919 | `sai thuật ngữ văn hóa` | 'Chiếc mõ cổ' (nhạc khí gõ bằng gỗ trong chùa) bị dịch nhầm thành 'bol de bois' (cái bát gỗ); lặp lại ở blocks[9], blocks[10]. **→ Gợi ý:** Sửa 'bol de bois' thành 'poisson de bois' hoặc 'bloc de bois liturgique'. |
| `ja` | 🟠 HIGH | `blocks[5]` | Ngôi chùa được Hòa thượng Thích Minh Phước khai lập vào năm 1838 | この寺は1838年、明命帝の治世下で、ティック・ミン・フオン和尚によって開かれました。 | `sai tên nhân vật` | Tên Hòa thượng 'Thích Minh Phước' bị phiên âm sai thành 'ティック・ミン・フオン' (Hương/Phương) thay vì 'フオック' (Phước). **→ Gợi ý:** Sửa thành 'ティック・ミン・フオック和尚' hoặc dùng Hán tự '釈明福和尚' như ở description. |
| `zh` | 🟠 HIGH | `blocks[5]` | cùng hệ thống tượng thờ, liễn đối và kinh sách Hán tự có giá trị. | 以及具有价值的汉字匾额、对联和经书系统。 | `dịch sai nghĩa` | Bỏ sót 'tượng thờ' (佛像) và dịch thay bằng '匾额' (hoành phi). **→ Gợi ý:** Sửa thành '以及具有价值的佛像、对联和汉字经书系统。' |
| `es` | 🟡 MEDIUM | `blocks[5]` | cùng hệ thống tượng thờ, liễn đối và kinh sách Hán tự có giá trị. | junto con un sistema de estatuas de culto, biombos y escrituras en caracteres chinos de valor. | `sai thuật ngữ văn hóa` | 'liễn đối' (câu đối) bị dịch nhầm thành 'biombos' (bình phong). **→ Gợi ý:** Sửa 'biombos' thành 'pareados' hoặc 'coplas paralelas'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại 461 Hùng Vương, phường Sa Đéc, tỉnh Đồng Tháp. | 동탑성 사덱 방 461 Hùng Vương에 위치해 있습니다. | `từ tiếng Việt sót` | Địa chỉ '461 Hùng Vương' bị giữ nguyên tiếng Việt chữ Latin giữa câu tiếng Hàn. **→ Gợi ý:** Phiên âm sang tiếng Hàn, ví dụ: '훙브엉 거리 461번지'. |
