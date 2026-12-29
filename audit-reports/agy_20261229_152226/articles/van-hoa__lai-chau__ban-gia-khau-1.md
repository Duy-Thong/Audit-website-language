# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-gia-khau-1`

- **Route:** `/van-hoa/lai-chau/ban-gia-khau-1`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-gia-khau-1
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-gia-khau-1.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-gia-khau-1 | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-gia-khau-1 | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-gia-khau-1 | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-gia-khau-1 | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-gia-khau-1 | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-gia-khau-1 | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-gia-khau-1 | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm thành phố Lai Châu khoảng 5–10 km... | 라이쩌우시 중심에서 서쪽으로 약 510km 떨어진 작은 계곡에 위치한 | `number_error` | Mất dấu gạch nối trong khoảng cách '5–10 km', làm sai lệch nghiêm trọng thành '510km'. | 약 5~10km 떨어진 |
| `ja` | 🔵 LOW | `headings[11], headings[12], headings[13] / blocks[19], blocks[20], blocks[21]` | Bản Thèn / Động Thiên Môn / Động Thiên Đường | Thèn村 / Thiên Môn洞窟 / Thiên Đường洞窟 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán/Nhật (CJK) trong tên địa danh lân cận. | テン村 / ティエンモン洞窟 / ティエンドゥオン洞窟 |
| `zh` | 🔵 LOW | `headings[11], headings[12], headings[13] / blocks[19], blocks[20], blocks[21]` | Bản Thèn / Động Thiên Môn / Động Thiên Đường | Thèn村 / Thiên Môn洞 / Thiên Đường洞 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (CJK) trong tên địa danh lân cận. | 滕村 / 天门洞 / 天堂洞 |
