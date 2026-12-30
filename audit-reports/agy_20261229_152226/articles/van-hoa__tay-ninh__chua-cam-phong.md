# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-cam-phong`

- **Route:** `/van-hoa/tay-ninh/chua-cam-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-cam-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-cam-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-cam-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-cam-phong | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-cam-phong | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-cam-phong | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-cam-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-cam-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-cam-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[2], blocks[4], blocks[5]` | bên dòng Vàm Cỏ Đông / sông Vàm Cỏ Đông | 바우꼬동 강변의 / 바우꼬동 강변에 | `wrong_place_name` | Phiên âm sai tên sông Vàm Cỏ Đông thành '바우꼬동' (Bàu Cỏ Đông thay vì Vàm Cỏ Đông). | 밤꼬동 강변의 / 밤꼬동 강 |
| `zh` | 🟠 HIGH | `headings[2], blocks[4], blocks[5]` | bên dòng Vàm Cỏ Đông / sông Vàm Cỏ Đông | 位于油汀河畔 / 油汀河 | `wrong_place_name` | Dịch nhầm sông Vàm Cỏ Đông thành '油汀河' (sông Dầu Tiếng). | 位于威古东河畔 / 威古东河 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[11]` | Chùa Pháp Bảo | Pháp Bảo寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Pháp Bảo) với chữ Hán (寺). | ファップバオ寺 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[12]` | Chùa Bảo Pháp | Bảo Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với chữ Hán (寺). | バオファップ寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Hiệp Long | Hiệp Long寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Hiệp Long) với chữ Hán (寺). | ヒエップロン寺 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[11]` | Chùa Pháp Bảo | Pháp Bảo 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Pháp Bảo) với tiếng Hàn (사찰). | 파프바오 사원 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[12]` | Chùa Bảo Pháp | Bảo Pháp 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với tiếng Hàn (사찰). | 바오파프 사원 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Hiệp Long | Hiệp Long 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Hiệp Long) với tiếng Hàn (사찰). | 히엡롱 사원 |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[16]` | Chùa Thiền Lâm (Chùa Gò Kén) | 禅林寺（高棉丘寺） | `wrong_place_name` | Dịch sai tên 'Chùa Gò Kén' thành '高棉丘寺' (chùa Gò Cao Miên / Khmer). | 禅林寺（鹅茧寺） |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[11]` | Chùa Pháp Bảo | Pháp Bảo寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Pháp Bảo) với chữ Hán (寺). | 法宝寺 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[12]` | Chùa Bảo Pháp | Bảo Pháp寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bảo Pháp) với chữ Hán (寺). | 保法寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Hiệp Long | Hiệp Long寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Hiệp Long) với chữ Hán (寺). | 协隆寺 |
