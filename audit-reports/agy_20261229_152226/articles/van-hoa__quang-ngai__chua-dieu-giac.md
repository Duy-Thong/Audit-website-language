# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-dieu-giac`

- **Route:** `/van-hoa/quang-ngai/chua-dieu-giac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-dieu-giac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-dieu-giac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-dieu-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-dieu-giac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-dieu-giac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-dieu-giac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-dieu-giac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-dieu-giac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-dieu-giac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Chùa Diệu Giác là ngôi cổ tự hơn 400 năm tuổi tại huyện Bình Sơn... nổi bật với kiến trúc cổ kính linh... | 妙覚寺はビンソン県にある樹齢400年以上の古刹で...古風で神聖な建築と、玄珍公主を祀る庵で知られています。 | `mistranslation_and_hallucination` | Dùng sai '樹齢' (tuổi cây) cho tuổi ngôi chùa và bịa thêm chi tiết '玄珍公主を祀る庵' (am thờ Công chúa Huyền Trân) không có trong bài. | 妙覚寺はビンソン県にある創建400年以上の古刹で、阮主から勅賜の額を授かり、阮朝時代に改名されました。古風で神聖な建築で知られています。 |
| `ko` | 🟠 HIGH | `description` | Chùa Diệu Giác là ngôi cổ tự hơn 400 năm tuổi... nổi bật với kiến trúc cổ kính linh... | 지에우 지악 사원은 빈선 현에 위치한 400년 이상 된 고찰로... 고풍스럽고 신성한 건축과 후옌쩐 공주를 모시는 암자로 유명합니다. | `hallucination` | Bịa thêm nội dung '후옌쩐 공주를 모시는 암자' (am thờ Công chúa Huyền Trân) không hề tồn tại trong bản gốc tiếng Việt hay lịch sử Chùa Diệu Giác. | ...고풍스럽고 신성한 건축으로 유명합니다. |
| `zh` | 🟠 HIGH | `description` | Chùa Diệu Giác là ngôi cổ tự hơn 400 năm tuổi... nổi bật với kiến trúc cổ kính linh... | 妙觉寺是位于平山县的一座拥有400多年历史的古寺...以其古老神圣的建筑和玄珍公主庵而闻名。 | `hallucination` | Bịa thêm chi tiết '玄珍公主庵' (am Huyền Trân Công chúa) không có trong bản gốc tiếng Việt. | ...以其古老神圣的建筑而闻名。 |
| `de` | 🟡 MEDIUM | `blocks[5]` | dưới triều Thiệu Trị | unter der Thiệu-Trị-Dynastie | `historical_error` | Thiệu Trị là niên hiệu/triều vua thuộc nhà Nguyễn, không phải một triều đại riêng biệt ('Dynastie'). | unter der Herrschaft von Kaiser Thiệu Trị |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Khánh Vân / Chùa Bửu Hoà / Chùa Thiên Ấn | Khánh Vân寺 / Bửu Hoà寺 / Thiên Ấn寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Kanji '寺' ở phần Địa điểm gần đây. | カインヴァン寺 / ブウホア寺 / ティエンアン寺 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Khánh Vân / Chùa Bửu Hoà / Chùa Thiên Ấn | Khánh Vân 사찰 / Bửu Hoà 사찰 / Thiên Ấn 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Hangul '사찰' ở phần Địa điểm gần đây. | 카인반 사원 / 부우호아 사찰 / 티엔언 사원 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Khánh Vân / Chùa Bửu Hoà / Chùa Thiên Ấn | Khánh Vân寺 / Bửu Hoà寺 / Thiên Ấn寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' ở phần Địa điểm gần đây. | 庆云寺 / 宝和寺 / 天印寺 |
| `fr` | 🔵 LOW | `blocks[8], blocks[10]` | Đại Hùng Bửu Điện | le Grand Bouddha Hall (Đại Hùng Bửu Điện) | `mixed_language` | Lẫn cụm từ tiếng Anh 'Grand Bouddha Hall' trong văn bản tiếng Pháp. | la grande salle du Bouddha (Đại Hùng Bửu Điện) |
