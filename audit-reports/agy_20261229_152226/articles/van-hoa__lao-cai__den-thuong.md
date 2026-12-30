# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-thuong`

- **Route:** `/van-hoa/lao-cai/den-thuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-thuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-thuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-thuong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-thuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-thuong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | Đền Thượng Lào Cai, còn gọi là Thánh Trần Từ, nằm trên đồi Hỏa Hiệu thuộc núi Mai Lĩnh, phường Lào Cai, tỉnh Lào Cai, gầ | 라오까이 던트엉은 탄쩐뜨라고도 불리며, 라오까이省 라오까이坊 마이린 산에 속한 호아히에우 언덕에 위치해 있고, 라오까이 국제 국경 검문소 근처에 있습니다. 남티 강을 내려다보는 높은 위치에서, 이 사원은 북쪽 국경 | `hanzi_in_ko` | Sót chữ Hán ngoài ngoặc (坊省) trong thân bài tiếng Hàn | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `de` | 🟡 MEDIUM | `blocks[11]` | được công nhận là Cây Di sản Việt Nam | wurde der Banyanbaum von Thượng-Tempel als Vietnamesisches Erbe-Baum anerkannt | `grammar_error` | Sai giống tính từ tiếng Đức: 'Baum' là giống đực, phải dùng 'Vietnamesischer', không phải 'Vietnamesisches'. | Sửa thành 'Vietnamesischer Erbe-Baum'. |
| `de` | 🟡 MEDIUM | `blocks[8]` | tiền đường, trung đường, hậu cung, Tả vu, Hữu vu... hoành phi, câu đối | tiền đường, trung đường, hậu cung, Tả vu, Hữu vu... System von hoành phi und câu đối | `untranslated_word` | Sót nhiều từ kiến trúc tiếng Việt ('tiền đường', 'trung đường', 'hậu cung', 'hoành phi', 'câu đối') không dịch sang tiếng Đức. | Dịch sang tiếng Đức (vd: 'Vorhalle, Mittelhalle, Allerheiligstes... horizontalen Tafeln und Spruchpaaren'). |
| `es` | 🟡 MEDIUM | `blocks[8]` | tiền đường, trung đường, hậu cung, Tả vu, Hữu vu... hoành phi, câu đối | tien duong, trung duong, hau cung, Ta vu, Huu vu... sistema de hoanh phi y cau doi | `untranslated_word` | Sót nhiều từ kiến trúc tiếng Việt ('tien duong', 'trung duong', 'hau cung', 'hoanh phi', 'cau doi') không dịch sang tiếng Tây Ban Nha. | Dịch sang tiếng Tây Ban Nha (vd: 'sala delantera, sala central, santuario trasero... placas horizontales y dísticos'). |
| `fr` | 🟡 MEDIUM | `blocks[8]` | tiền đường, trung đường, hậu cung, Tả vu, Hữu vu... hoành phi, câu đối | tiền đường, trung đường, hậu cung, Tả vu, Hữu vu... système de hoành phi et de câu đối | `untranslated_word` | Sót nhiều từ kiến trúc tiếng Việt ('tiền đường', 'trung đường', 'hậu cung', 'hoành phi', 'câu đối') không dịch sang tiếng Pháp. | Dịch sang tiếng Pháp (vd: 'hall avant, hall central, sanctuaire arrière... panneaux horizontaux et sentences parallèles'). |
| `en` | 🔵 LOW | `blocks[11]` | cây đa cổ thụ hơn 300 năm tuổi | is a ancient banyan tree over 300 years old | `grammar_error` | Lỗi mạo từ tiếng Anh: 'a ancient' phải là 'an ancient'. | Sửa thành 'an ancient banyan tree'. |
