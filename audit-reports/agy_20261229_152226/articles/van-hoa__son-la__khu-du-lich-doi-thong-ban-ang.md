# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang`

- **Route:** `/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__khu-du-lich-doi-thong-ban-ang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[2], headings[4], blocks[4], blocks[5], blocks[9], blocks[11]` | người Thái / người Thái trắng | cultura tailandesa / pueblo tailandés blanco | `cultural_term` | Dịch nhầm dân tộc Thái (ở Việt Nam) thành 'tailandés' (người Thái Lan). | etnia thái / pueblo thái blanco |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán Nhật (寺). | フオンホアン寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi洞窟 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Nhật (洞窟). | ゾイ洞窟 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | múa sạp | 사팝 춤 | `mistranslation` | Phiên âm sai lỗi chính tả từ 'múa sạp' thành '사팝 춤'. | 대나무 춤(múa sạp) |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (사찰). | 프엉호앙 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi 동굴 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hàn (동굴). | 저이 동굴 |
| `ko` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Khu du lịch Đồi Thông Bản Áng | 동이 통 반안 관광지 | `mistranslation` | Phiên âm sai cụm 'Đồi Thông Bản Áng' thành '동이 통 반안' thay vì dịch nghĩa 'Đồi Thông' và thống nhất '반앙' như trong thân bài. | 반앙 소나무 언덕 관광지 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (寺). | 凤凰寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi洞 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán (洞). | 蝙蝠洞 |
