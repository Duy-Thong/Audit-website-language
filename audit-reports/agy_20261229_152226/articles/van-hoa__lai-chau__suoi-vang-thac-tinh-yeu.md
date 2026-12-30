# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`

- **Route:** `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__suoi-vang-thac-tinh-yeu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Sa Pa, tỉnh Lào Cai | 라이쩌우성 사파시에 속한 | `wrong_name` | Dịch sai tên tỉnh 'tỉnh Lào Cai' thành '라이쩌우성' (tỉnh Lai Châu). | 라오까이성 사파방에 속한 |
| `ko` | 🟠 HIGH | `description` | thuộc địa bàn... | 라이쩌우성 사파 지역에 속합니다. | `wrong_name` | Ghi sai địa danh 'Sa Pa thuộc tỉnh Lai Châu' (Sa Pa thuộc tỉnh Lào Cai, và mâu thuẫn ngay với vế trước 'không thuộc tỉnh Lai Châu'). | 라오까이성 사파 지역에 속합니다. |
