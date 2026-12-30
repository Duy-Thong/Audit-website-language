# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-du-hang`

- **Route:** `/van-hoa/hai-phong/chua-du-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-du-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-du-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-du-hang | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title,h1,headings[0],headings[2],blocks[5]` | Chùa Dư Hàng ... số 121 phố Dư Hàng | 즈하당 사원 ... 즈하당 거리 121번지 | `wrong_proper_name` | Tên riêng 'Dư Hàng' bị phiên âm sai thành '즈하당' (thêm âm '다') xuyên suốt bài thay vì '즈항'. | Đổi '즈하당' thành '즈항' (즈항 사원, 즈항 거리). |
| `ko` | 🟡 MEDIUM | `blocks[11]` | như khánh, chuông đồng lớn | 큰 동경, 동종과 함께 | `mistranslation` | 'khánh' (nhạc khí bằng đá/đồng) bị dịch nhầm thành '동경' (đồng kính = gương đồng). | Đổi '동경' thành '경쇠'. |
| `ko` | 🔵 LOW | `title` | Chùa Dư Hàng - Hải Phòng \| Deep Culture | 즈하당 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
