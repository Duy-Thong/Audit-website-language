# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-dien-co`

- **Route:** `/van-hoa/nghe-an/den-dien-co`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-dien-co
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-dien-co.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-dien-co | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-dien-co | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8], blocks[11]` | Đền cũng phối thờ Thái sư Cương Quốc công Nguyễn Xí... | 祠はまた、太師剛国公阮廌、阮式万... | `wrong_person_name` | Tên nhân vật lịch sử 'Nguyễn Xí' bị dịch nhầm sang chữ Hán của Nguyễn Trãi ('阮廌'). | Sửa '阮廌' thành '阮熾' hoặc phiên âm 'グエン・シー'. |
| `ja` | 🔵 LOW | `description, blocks[5], blocks[11], blocks[21]` | ...khởi dựng thời Lê Trung Hưng... | ...黎中兴期に創建された歴史的・文化的・精神的遺跡です。 | `mixed_script` | Dùng chữ Hán giản thể '兴' trong '黎中兴期' thay vì chữ Kanji Nhật '興'. | Sửa '黎中兴' thành '黎中興'. |
