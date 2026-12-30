# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/quan-am-tu`

- **Route:** `/van-hoa/tay-ninh/quan-am-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/quan-am-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__quan-am-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/quan-am-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/quan-am-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/quan-am-tu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/quan-am-tu | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/quan-am-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/quan-am-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/quan-am-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[10]` | với lối tiếp cận qua những bậc đá men theo sườn núi | der Zugang führt über Steinbänke, die dem Berghang folgen | `MISTRANSLATION` | 'Steinbänke' nghĩa là ghế đá, dịch sai từ 'bậc đá' (Steinstufen / Steintreppen). | der Zugang führt über Steinstufen, die dem Berghang folgen |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm寺 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Quan Âm) với chữ Hán tiếng Nhật (寺). | 観音寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Núi Bà Đen | Bà Đen山 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với chữ Hán tiếng Nhật (山). | バー・デン山 |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[20]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `CULTURAL_TERM` | '성당' là nhà thờ Công giáo, dùng để dịch Tòa Thánh Cao Đài Tây Ninh là sai thuật ngữ tôn giáo. | 떠이닌 성좌 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm 사찰 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Quan Âm) với tiếng Hàn (사찰). | 관음사 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[17]` | Núi Bà Đen | Bà Đen산 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với tiếng Hàn (산). | 바덴산 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Quan Âm | Quan Âm寺 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Quan Âm) với chữ Hán (寺). | 观音寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Núi Bà Đen | Bà Đen山 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Bà Đen) với chữ Hán (山). | 黑婆山 |
| `zh` | 🔵 LOW | `blocks[5]` | Chùa Quan Âm, còn gọi là Quan Âm Tự | 观音寺，又称观音寺 | `MISTRANSLATION` | Dịch cả hai tên gọi thành '观音寺' khiến câu bị lặp nghĩa ('Chùa Quan Âm, còn gọi là Chùa Quan Âm'). | 观音寺（又称Quan Âm Tự） |
