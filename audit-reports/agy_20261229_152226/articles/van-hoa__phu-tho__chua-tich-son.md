# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/chua-tich-son`

- **Route:** `/van-hoa/phu-tho/chua-tich-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/chua-tich-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__chua-tich-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/chua-tich-son | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/chua-tich-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-tich-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/chua-tich-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title / h1 / description / blocks[2,4,5,6,7]` | Chùa Tích Sơn / phường Tích Sơn | 뚝선 사원 / 뚝선 방 | `mistranslation_proper_noun` | Phiên âm sai tên 'Tích Sơn' thành '뚝선' (Túc Sơn/Đúc Sơn) thay vì '틱선' hoặc '적산(積山)'. | Sửa '뚝선' thành '틱선'. |
| `zh` | 🟠 HIGH | `blocks[4]` | thành phố Vĩnh Yên, tỉnh Vĩnh Phúc | 此前属永福省永安 city 积山坊 | `mixed_script` | Lẫn từ tiếng Anh 'city' vào giữa câu tiếng Trung thay vì chữ '市'. | Sửa '永安 city' thành '永安市'. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | vùng trung du Bắc Bộ | dans la région du moyen delta du Nord | `mistranslation` | Dịch sai 'trung du' (vùng đồi/bán sơn địa) thành 'moyen delta' (đồng bằng). | Sửa thành 'dans la moyenne région du Nord'. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | tại vùng trung du Bắc Bộ | 북부 중부 지역 불교의 발전 과정을 반영하고 | `mistranslation` | Dịch sai 'vùng trung du Bắc Bộ' (vùng đồi núi chuyển tiếp) thành '북부 중부 지역' (miền trung Bắc Bộ). | Sửa thành '북부 중류(구릉) 지역'. |
