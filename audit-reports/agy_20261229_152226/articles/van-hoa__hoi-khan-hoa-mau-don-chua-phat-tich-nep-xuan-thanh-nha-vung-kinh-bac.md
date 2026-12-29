# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac`

- **Route:** `/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng Kinh Bắc | 팟띳 사찰의 모란 감상 축제 - 경북 지역의 우아한 봄맞이 풍습 - 박닌 \| Deep Culture | `wrong_proper_name` | Dịch sai địa danh 'Kinh Bắc' thành '경북' (tỉnh Gyeongsangbuk-do của Hàn Quốc). Lặp lại ở h1, headings[0], blocks[2]. | Sửa '경북' thành '낀박(Kinh Bắc)'. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Lễ hội Khán hoa mẫu đơn chùa Phật Tích | chùa Phật Tíchの牡丹観賞祭礼 | `untranslated_term` | Sót danh từ chung tiếng Việt 'chùa' trong câu tiếng Nhật. | Sửa thành 'Phật Tích寺' hoặc '仏跡寺'. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | chính quyền xã Phật Tích | Phật Tích 사가 있는 마을의 행정 당국은 | `untranslated_term` | Sót chữ Latin tiếng Việt 'Phật Tích' trong câu tiếng Hàn (các đoạn trên đều viết '팟띳'). | Sửa 'Phật Tích 사' thành '팟띳 사'. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | chùa Phật Tích... thời Lý... xứ Kinh Bắc... Quan họ | Phật Tích 사의 Khán hoa mẫu đơn 축제는 Lý 왕조... Kinh Bắc 지방... Quan họ 선율은 | `untranslated_term` | Sót nhiều từ tiếng Việt ('Phật Tích', 'Khán hoa mẫu đơn', 'Lý', 'Kinh Bắc', 'Quan họ') trong câu tiếng Hàn. | Chuyển sang Hangul nhất quán với các đoạn trước: '팟띳 사원', '모란 감상', '리 왕조', '낀박', '꽌호'. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | chính quyền xã Phật Tích | Phật Tích乡政府与寺方紧密配合 | `untranslated_term` | Sót chữ Latin tiếng Việt 'Phật Tích' trong câu tiếng Trung (đoạn trên đã dịch là '佛迹乡'). | Sửa 'Phật Tích乡' thành '佛迹乡'. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | chùa Phật Tích... người dân xứ Kinh Bắc... làn điệu Quan họ | Phật Tích寺的赏牡丹节庆...与Kinh Bắc地区...Quan họ曲调 | `untranslated_term` | Sót chữ Latin tiếng Việt 'Phật Tích', 'Kinh Bắc', 'Quan họ' trong câu tiếng Trung. | Thay bằng '佛迹寺', '京北地区', '官贺曲调' cho nhất quán. |
| `en` | 🔵 LOW | `blocks[15]` | trên thuyền rồng, tại thủy đình và sân chùa | on dragon boats, at the thủy đình and in the pagoda courtyard | `untranslated_term` | Sót danh từ tiếng Việt 'thủy đình' chưa dịch sang tiếng Anh. | Sửa 'at the thủy đình' thành 'at the water pavilion'. |
