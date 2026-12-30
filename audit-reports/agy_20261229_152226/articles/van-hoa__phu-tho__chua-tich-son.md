# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-tich-son`

- **Route:** `/van-hoa/phu-tho/chua-tich-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-tich-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-tich-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-tich-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-tich-son | 🟠 HIGH | 5 | 2 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-tich-son | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-tich-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-tich-son | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings / blocks` | 12 headings / 20 blocks (có 8 địa điểm gần đây) | 7 headings / 15 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây ở cuối cả headings và blocks: Đình Thổ Tang, Đền Tam Giang Bạch Hạc, Thiền viện Trúc Lâm Tây Thiên, Khu di tích Quốc Gia Đặc Biệt Tây Thiên, Đền Ngự Dội. | Bổ sung đầy đủ 5 địa điểm gần đây còn thiếu vào cuối headings và blocks. |
| `ko` | 🟠 HIGH | `headings[9] / blocks[17]` | Thiền viện Trúc Lâm Tây Thiên | 죽림 대이전 선원 | `mistranslation_proper_noun` | Dịch sai địa danh 'Tây Thiên' thành '대이전' thay vì '떠이티엔'. | Sửa thành '죽림 떠이티엔 선원'. |
| `ko` | 🟠 HIGH | `title / h1 / description / blocks[2,4,5,6,7]` | Chùa Tích Sơn / phường Tích Sơn | 뚝선 사원 / 뚝선 방 | `mistranslation_proper_noun` | Phiên âm sai tên 'Tích Sơn' thành '뚝선' (Túc Sơn/Đúc Sơn) thay vì '틱선' hoặc '적산(積山)'. | Sửa '뚝선' thành '틱선'. |
| `zh` | 🟠 HIGH | `blocks[4]` | thành phố Vĩnh Yên, tỉnh Vĩnh Phúc | 此前属永福省永安 city 积山坊 | `mixed_script` | Lẫn từ tiếng Anh 'city' vào giữa câu tiếng Trung thay vì chữ '市'. | Sửa '永安 city' thành '永安市'. |
| `zh` | 🟠 HIGH | `headings[7] / blocks[15]` | Đình Thổ Tang | 土江亭 | `mistranslation_proper_noun` | Dịch sai địa danh 'Thổ Tang' thành '土江' (Thổ Giang). | Sửa thành '土唐亭' hoặc '土桑亭'. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | vùng trung du Bắc Bộ | dans la région du moyen delta du Nord | `mistranslation` | Dịch sai 'trung du' (vùng đồi/bán sơn địa) thành 'moyen delta' (đồng bằng). | Sửa thành 'dans la moyenne région du Nord'. |
| `ja` | 🟡 MEDIUM | `headings[4..6] / blocks[12..14]` | Chùa Hà Tiên / Đình Hương Canh / Đền Bắc Cung | Hà Tiên寺 / Hương Canh亭 / Bắc Cung祠 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán (寺, 亭, 祠) trong mục địa điểm gần đây. | Chuyển sang Katakana hoặc Hán tự tiếng Nhật nhất quán. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | tại vùng trung du Bắc Bộ | 북부 중부 지역 불교의 발전 과정을 반영하고 | `mistranslation` | Dịch sai 'vùng trung du Bắc Bộ' (vùng đồi núi chuyển tiếp) thành '북부 중부 지역' (miền trung Bắc Bộ). | Sửa thành '북부 중류(구릉) 지역'. |
| `ko` | 🟡 MEDIUM | `headings[11] / blocks[19]` | Đền Ngự Dội | 응오이 사원 | `mistranslation_proper_noun` | Phiên âm sai tên 'Ngự Dội' thành '응오이'. | Sửa thành '응으조이 사당'. |
| `ko` | 🟡 MEDIUM | `headings[4..6] / blocks[12..14]` | Chùa Hà Tiên / Đình Hương Canh / Đền Bắc Cung | Hà Tiên 사찰 / Hương Canh 정자 / Bắc Cung 사당 | `mixed_script` | Trộn tên tiếng Việt có dấu với Hangul trong mục địa điểm gần đây. | Phiên âm sang Hangul nhất quán (하띠엔 사찰 / 흐엉까인 사당 / 박궁 사당). |
| `zh` | 🟡 MEDIUM | `headings[4..6] / blocks[12..14]` | Chùa Hà Tiên / Đình Hương Canh / Đền Bắc Cung | Hà Tiên寺 / Hương Canh古亭 / Bắc Cung庙 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán trong mục địa điểm gần đây. | Dịch hoàn toàn sang chữ Hán (河仙寺 / 香粳亭 / 北宫祠). |
