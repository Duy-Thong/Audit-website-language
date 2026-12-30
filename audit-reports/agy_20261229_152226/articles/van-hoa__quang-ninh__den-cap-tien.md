# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-cap-tien`

- **Route:** `/van-hoa/quang-ninh/den-cap-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-cap-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-cap-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-cap-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-cap-tien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-cap-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-cap-tien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-cap-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-cap-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-cap-tien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[12], blocks[21]` | Chùa Bảo Hải Linh Thông | バオハイリンhton寺 | `typo_mixed_script` | Lỗi đánh máy lẫn ký tự Latin 'hton' vào giữa chữ Katakana ('リンhton'). | バオハイリントン寺 |
| `zh` | 🟠 HIGH | `blocks[11]` | con gái của Trần Quốc Tảng, con trai thứ ba của Hưng Đạo Đại Vương Trần Quốc Tuấn. | 她是陈国峻之子陈国让的女儿，而陈国让是兴道大王陈国峻的第三子。 | `wrong_name` | Dịch sai tên nhân vật lịch sử Trần Quốc Tảng thành '陈国让' (Trần Quốc Nhượng). | 她是兴道大王陈国峻第三子陈国𠺫的女儿。 |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Đền Cửa Ông / Chùa Phả Thiên / Chùa Cái Bầu | Cửa Ông祠 / Phả Thiên寺 / Cái Bầu寺 | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán trong mục Địa điểm gần đây. | クアオン祠 / パーティエン寺 / カイバウ寺 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Đền Cửa Ông / Chùa Phả Thiên / Chùa Cái Bầu | Cửa Ông 사당 / Phả Thiên 사찰 / Cái Bầu 사찰 | `mixed_script` | Sót tên tiếng Việt có dấu trong mục Địa điểm gần đây. | 꾸어옹 사당 / 파티엔 사찰 / 까이바우 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[16..18]` | Đền Cửa Ông / Chùa Phả Thiên / Chùa Cái Bầu | Cửa Ông庙 / Phả Thiên寺 / Cái Bầu寺 | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán trong mục Địa điểm gần đây. | 翁门祠 / 普天寺 / 丐鲍寺 |
