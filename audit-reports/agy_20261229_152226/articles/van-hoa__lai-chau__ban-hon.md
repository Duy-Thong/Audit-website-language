# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-hon`

- **Route:** `/van-hoa/lai-chau/ban-hon`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-hon
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-hon.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-hon | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-hon | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-hon | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-hon | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-hon | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-hon | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-hon | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | nằm cách trung tâm thành phố Lai Châu khoảng 12–15 km. | 라이쩌우 시 중심에서 약 1215km 떨어져 있습니다. | `number_error` | Mất dấu gạch nối trong khoảng cách '12–15 km', làm sai lệch nghiêm trọng thành '1215km'. | 라이쩌우 시 중심에서 약 12~15km 떨어져 있습니다. |
| `de` | 🔵 LOW | `blocks[9]` | rau rừng và măng theo mùa. | Wildgemüse und saisonalen Bambussprossen genießen. | `grammar_error` | Sai biến cách tính từ tiếng Đức ở cách 4 (Akkusativ) số nhiều không có mạo từ: dùng 'saisonalen' thay vì 'saisonale'. | Wildgemüse und saisonale Bambussprossen genießen. |
| `ja` | 🔵 LOW | `headings[11], headings[13] / blocks[19], blocks[21]` | Bản Thẳm / Bản San Thàng | Thẳm村 / San Thàng村 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán/Nhật (CJK) trong tên địa danh lân cận. | タム村 / サンタン村 |
| `zh` | 🔵 LOW | `headings[11], headings[13] / blocks[19], blocks[21]` | Bản Thẳm / Bản San Thàng | Thẳm村 / San Thàng村 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (CJK) trong tên địa danh lân cận. | 坦村 / 三塘村 |
