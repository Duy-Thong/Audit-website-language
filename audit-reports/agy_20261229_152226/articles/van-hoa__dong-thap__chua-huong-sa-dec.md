# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-huong-sa-dec`

- **Route:** `/van-hoa/dong-thap/chua-huong-sa-dec`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-huong-sa-dec
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-huong-sa-dec.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-huong-sa-dec | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-huong-sa-dec | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-huong-sa-dec | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-huong-sa-dec | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-huong-sa-dec | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `headings[4]` | Chiếc mõ cổ và những bản kinh khắc gỗ năm 1919 | Le bol de bois ancien et les planches d'impression de sutras gravées sur bois de 1919 | `sai thuật ngữ văn hóa` | 'Chiếc mõ cổ' (nhạc khí gõ bằng gỗ trong chùa) bị dịch nhầm thành 'bol de bois' (cái bát gỗ); lặp lại ở blocks[9], blocks[10]. | Sửa 'bol de bois' thành 'poisson de bois' hoặc 'bloc de bois liturgique'. |
| `ja` | 🟠 HIGH | `blocks[5]` | Ngôi chùa được Hòa thượng Thích Minh Phước khai lập vào năm 1838 | この寺は1838年、明命帝の治世下で、ティック・ミン・フオン和尚によって開かれました。 | `sai tên nhân vật` | Tên Hòa thượng 'Thích Minh Phước' bị phiên âm sai thành 'ティック・ミン・フオン' (Hương/Phương) thay vì 'フオック' (Phước). | Sửa thành 'ティック・ミン・フオック和尚' hoặc dùng Hán tự '釈明福和尚' như ở description. |
| `zh` | 🟠 HIGH | `blocks[5]` | cùng hệ thống tượng thờ, liễn đối và kinh sách Hán tự có giá trị. | 以及具有价值的汉字匾额、对联和经书系统。 | `dịch sai nghĩa` | Bỏ sót 'tượng thờ' (佛像) và dịch thay bằng '匾额' (hoành phi). | Sửa thành '以及具有价值的佛像、对联和汉字经书系统。' |
| `es` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[5]` | cùng hệ thống tượng thờ, liễn đối và kinh sách Hán tự có giá trị. | junto con un sistema de estatuas de culto, biombos y escrituras en caracteres chinos de valor. | `sai thuật ngữ văn hóa` | 'liễn đối' (câu đối) bị dịch nhầm thành 'biombos' (bình phong). | Sửa 'biombos' thành 'pareados' hoặc 'coplas paralelas'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 타인르엉 사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='타인르엉 사' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại 461 Hùng Vương, phường Sa Đéc, tỉnh Đồng Tháp. | 동탑성 사덱 방 461 Hùng Vương에 위치해 있습니다. | `từ tiếng Việt sót` | Địa chỉ '461 Hùng Vương' bị giữ nguyên tiếng Việt chữ Latin giữa câu tiếng Hàn. | Phiên âm sang tiếng Hàn, ví dụ: '훙브엉 거리 461번지'. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 清涼寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清涼寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Hương Sa Đéc - Đồng Tháp \| Deep Culture | サデックのフオン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Hương Sa Đéc - Đồng Tháp \| Deep Culture | 사덱 흐엉 사원 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
