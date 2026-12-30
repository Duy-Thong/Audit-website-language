# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son`

- **Route:** `/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__dien-tho-phat-mau-ly-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[18]` | Nhà trưng bày Đội Hoàng Sa Bắc Hải | 박사 북해 황사대 전시관 | `mistranslation` | Dịch sai/thêm từ '박사' (tiến sĩ) không có trong tên gốc. | Sửa thành '호앙사-박하이 해대 전시관'. |
| `ko` | 🟠 HIGH | `title, h1, headings[0], blocks[2]` | Điện Thờ Phật Mẫu Lý Sơn | 리선 리선 불모전 | `duplication` | Lặp từ '리선' (Lý Sơn) hai lần liên tiếp trong tiêu đề và H1. | Sửa thành '리선 불모전'. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Tên địa danh gần đây trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật '寺'. | Chuyển sang katakana nhất quán như bài 1: 'ヴィンアン寺'. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Ân | Vĩnh Ân 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với tiếng Hàn '사찰' trong mục Địa điểm gần đây. | Chuyển thành '빈안 사원' (hoặc '빈안 사찰'). |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' trong mục Địa điểm gần đây. | Dịch hoàn toàn sang chữ Hán như bài 1: '永安寺'. |
