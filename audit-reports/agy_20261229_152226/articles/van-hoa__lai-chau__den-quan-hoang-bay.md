# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/den-quan-hoang-bay`

- **Route:** `/van-hoa/lai-chau/den-quan-hoang-bay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/den-quan-hoang-bay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__den-quan-hoang-bay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/den-quan-hoang-bay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/den-quan-hoang-bay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/den-quan-hoang-bay | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/den-quan-hoang-bay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/den-quan-hoang-bay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/den-quan-hoang-bay | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/den-quan-hoang-bay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[7], blocks[14]` | Cầu Kính | Kính Bridge | `leftover_vietnamese` | 'Kính' (glass) là danh từ chung bị giữ nguyên như tên riêng tiếng Việt. | Glass Bridge |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Cầu Kính | Kính橋 | `leftover_vietnamese` | 'Kính' (glass) bị giữ nguyên bằng tiếng Việt trong tên tiếng Nhật. | ガラス橋 |
| `ko` | 🟡 MEDIUM | `headings[13], blocks[20]` | Đền Hàng Phố | 하방포 사당 | `wrong_name` | Phiên âm sai tên 'Hàng Phố' thành '하방포' (thừa âm '방'). | 항포 사당 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Cầu Kính | Kính 다리 | `leftover_vietnamese` | 'Kính' (glass) bị giữ nguyên bằng tiếng Việt trong tên tiếng Hàn. | 유리 다리 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Cầu Kính | Kính桥 | `leftover_vietnamese` | 'Kính' (glass) bị giữ nguyên bằng tiếng Việt trong tên tiếng Trung. | 玻璃桥 |
