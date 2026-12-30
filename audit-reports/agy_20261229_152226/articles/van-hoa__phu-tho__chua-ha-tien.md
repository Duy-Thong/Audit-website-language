# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-ha-tien`

- **Route:** `/van-hoa/phu-tho/chua-ha-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-ha-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-ha-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-ha-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-ha-tien | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-ha-tien | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-ha-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-ha-tien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-ha-tien | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings / blocks` | 12 headings / 23 blocks (có 8 địa điểm gần đây) | 7 headings / 18 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây ở cuối cả headings và blocks: Đình Thổ Tang, Thiền viện Trúc Lâm Tây Thiên, Khu di tích Quốc Gia Đặc Biệt Tây Thiên, Đền Tam Giang Bạch Hạc, Đền Ngự Dội. | Bổ sung đầy đủ 5 địa điểm gần đây còn thiếu vào cuối headings và blocks. |
| `ko` | 🟠 HIGH | `headings[8] / blocks[19]` | Thiền viện Trúc Lâm Tây Thiên | 죽림 대이전 선원 | `mistranslation_proper_noun` | Dịch sai địa danh 'Tây Thiên' thành '대이전' (trong khi mục ngay sau đó dùng đúng '떠이티엔'). | Sửa thành '죽림 떠이티엔 선원' (또는 '쭉럼 떠이티엔 선원'). |
| `zh` | 🟠 HIGH | `description / blocks[7]` | Thánh Mẫu Lăng Thị Tiêu | 圣母女郎氏娇 | `mistranslation_proper_noun` | Dịch sai tên nhân vật lịch sử 'Lăng Thị Tiêu' thành '女郎氏娇' (Nữ Lang Thị Kiều). | Sửa thành '圣母凌氏椒' (hoặc '圣母凌氏箫'). |
| `zh` | 🟠 HIGH | `headings[7] / blocks[18]` | Đình Thổ Tang | 土江亭 | `mistranslation_proper_noun` | Dịch sai địa danh 'Thổ Tang' thành '土江' (Thổ Giang). | Sửa thành '土唐亭' hoặc '土桑亭'. |
| `ja` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Chùa Tích Sơn / Đình Hương Canh / Đền Bắc Cung | Tích Sơn寺 / Hương Canh亭 / Bắc Cung祠 | `mixed_script` | Trộn tên tiếng Việt có dấu (Tích Sơn, Hương Canh, Bắc Cung) với chữ Hán (寺, 亭, 祠) trong mục địa điểm gần đây. | Chuyển sang Katakana hoặc Hán tự tiếng Nhật nhất quán (ví dụ: 積山寺 / ティクソン寺). |
| `ko` | 🟡 MEDIUM | `description / blocks[8]` | sư Tịnh Huân | 딘후언 스님 | `mistranslation_proper_noun` | Phiên âm sai pháp danh 'Tịnh Huân' thành '딘후언' (dễ nhầm với Đình/Định). | Sửa thành '띤후언 스님'. |
| `ko` | 🟡 MEDIUM | `headings[11] / blocks[22]` | Đền Ngự Dội | 응오이 사원 | `mistranslation_proper_noun` | Phiên âm sai tên 'Ngự Dội' thành '응오이' (thiếu âm '으' và '조'). | Sửa thành '응으조이 사당'. |
| `ko` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Chùa Tích Sơn / Đình Hương Canh / Đền Bắc Cung | Tích Sơn 사찰 / Hương Canh 정자 / Bắc Cung 사당 | `mixed_script` | Trộn tên tiếng Việt có dấu (Tích Sơn, Hương Canh, Bắc Cung) với Hangul trong mục địa điểm gần đây. | Phiên âm sang Hangul nhất quán (ví dụ: 틱선 사원 / 흐엉까인 사당 / 박궁 사당). |
| `zh` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Chùa Tích Sơn / Đình Hương Canh / Đền Bắc Cung | Tích Sơn寺 / Hương Canh古亭 / Bắc Cung庙 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán (寺, 古亭, 庙) trong mục địa điểm gần đây. | Dịch hoàn toàn sang chữ Hán (积山寺 / 香粳亭 / 北宫祠). |
| `de` | 🔵 LOW | `blocks[9]` | khi đến lễ Phật và vãn cảnh tại Chùa Hà Tiên. | die zur Buddhaverehrung und zum Besichtigung der Landschaft zur Pagode Hà Tiên kommen. | `grammar` | Sai giống mạo từ tiếng Đức: 'Besichtigung' là giống cái nên phải dùng 'zur', không dùng 'zum'. | Sửa 'zum Besichtigung' thành 'zur Besichtigung'. |
