# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/den-tho-an-duong-vuong`

- **Route:** `/van-hoa/thanh-hoa/den-tho-an-duong-vuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/den-tho-an-duong-vuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__den-tho-an-duong-vuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/den-tho-an-duong-vuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[7]` | khi An Dương Vương cùng công chúa Mỵ Châu chạy về phương Nam | 相传，安阳王借媚珠公主南逃 | `mistranslation` | Dùng sai chữ '借' (mượn/nhờ) thay vì '携' hoặc '同' (cùng với). | 相传，安阳王携媚珠公主南逃 |
| `ja` | 🟡 MEDIUM | `blocks[11]` | các đạo sắc phong từ thời Lê Trung Hưng đến thời Nguyễn | 黎中兴朝から阮朝にかけての勅封 | `character_mixing` | Trộn chữ Hán giản thể Trung Quốc '兴' trong văn bản tiếng Nhật (đúng phải là '興'). | 黎中興朝から阮朝にかけての勅封 |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[20]` | Chùa Tăng Phúc | Tăng Phúc寺 | `character_mixing` | Sót tiếng Việt có dấu 'Tăng Phúc' ghép với chữ Hán '寺' trong tiếng Nhật. | タン・フック寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Lại Thành | Lại Thành寺 | `character_mixing` | Sót tiếng Việt có dấu 'Lại Thành' ghép với chữ Hán '寺' trong tiếng Nhật. | ライタイン寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Sùng Nghiêm | Sùng Nghiêm寺 | `character_mixing` | Sót tiếng Việt có dấu 'Sùng Nghiêm' ghép với chữ Hán '寺' trong tiếng Nhật. | スンギエム寺 |
| `ko` | 🟡 MEDIUM | `headings[11], blocks[20]` | Chùa Tăng Phúc | Tăng Phúc 사찰 | `character_mixing` | Sót tiếng Việt có dấu 'Tăng Phúc' ghép với tiếng Hàn '사찰'. | 땅푹 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Lại Thành | Lại Thành 사찰 | `character_mixing` | Sót tiếng Việt có dấu 'Lại Thành' ghép với tiếng Hàn '사찰'. | 라이타인 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Sùng Nghiêm | Sùng Nghiêm 사찰 | `character_mixing` | Sót tiếng Việt có dấu 'Sùng Nghiêm' ghép với tiếng Hàn '사찰'. | 숭응이엠 사찰 |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[20]` | Chùa Tăng Phúc | Tăng Phúc寺 | `character_mixing` | Sót tiếng Việt có dấu 'Tăng Phúc' ghép với chữ Hán '寺' trong tiếng Trung. | 增福寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Lại Thành | Lại Thành寺 | `character_mixing` | Sót tiếng Việt có dấu 'Lại Thành' ghép với chữ Hán '寺' trong tiếng Trung. | 赖城寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Sùng Nghiêm | Sùng Nghiêm寺 | `character_mixing` | Sót tiếng Việt có dấu 'Sùng Nghiêm' ghép với chữ Hán '寺' trong tiếng Trung. | 崇严寺 |
