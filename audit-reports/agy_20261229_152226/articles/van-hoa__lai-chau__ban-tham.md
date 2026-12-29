# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-tham`

- **Route:** `/van-hoa/lai-chau/ban-tham`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-tham
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-tham.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-tham | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-tham | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-tham | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-tham | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-tham | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-tham | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-tham | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm thành phố Lai Châu khoảng 14-15 km | 라이쩌우시 중심에서 남동쪽으로 약 1415km | `mistranslation_number` | Mất dấu gạch ngang giữa 14 và 15 khiến khoảng cách bị biến thành 1415km. | 약 14~15km |
| `de` | 🔵 LOW | `blocks[11]` | xôi ngũ sắc | fünfarbigen Klebreis | `typo` | Sai chính tả tiếng Đức, thiếu một chữ 'f' trong 'fünffarbigen'. | fünffarbigen Klebreis |
| `ja` | 🔵 LOW | `headings[11], blocks[20]` | Bản Hon | Hon村 | `mixed_script` | Dịch nửa vời, để lại chữ Latin 'Hon' ghép với Hán tự '村'. | バン・ホン |
| `ko` | 🔵 LOW | `headings[11], blocks[20]` | Bản Hon | Hon 마을 | `mixed_script` | Dịch nửa vời, để lại chữ Latin 'Hon' ghép với Hangul '마을'. | 반혼 마을 |
| `zh` | 🔵 LOW | `headings[11], blocks[20]` | Bản Hon | Hon村 | `mixed_script` | Dịch nửa vời, để lại chữ Latin 'Hon' ghép với Hán tự '村'. | 班浑村 |
