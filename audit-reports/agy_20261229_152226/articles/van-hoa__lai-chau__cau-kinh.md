# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/cau-kinh`

- **Route:** `/van-hoa/lai-chau/cau-kinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/cau-kinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__cau-kinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/cau-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/cau-kinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/cau-kinh | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/cau-kinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/cau-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/cau-kinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/cau-kinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | Nằm gần Cổng Trời | 천문대 근처 | `mistranslation` | 'Cổng Trời' (địa danh/cảnh quan) bị dịch nhầm thành '천문대' (đài thiên văn). | 천문(Cổng Trời) 근처 |
| `de` | 🟡 MEDIUM | `blocks[9]` | mặt cầu rộng khoảng 5m | mit einer etwa 5 m breiten Fahrbahn | `mistranslation` | Cầu kính đi bộ nhưng dịch 'mặt cầu' là 'Fahrbahn' (làn đường xe chạy). | mit einem etwa 5 m breiten Brückendeck |
| `ko` | 🟡 MEDIUM | `headings[17], blocks[26]` | Đền Hàng Phố | 하방포 사당 | `mistranslation_name` | Phiên âm sai tên 'Hàng Phố' thành '하방포' (Ha Bang Pho). | 항포 사당 |
| `ja` | 🔵 LOW | `headings[11], blocks[20]` | Đền Quan Hoàng Bảy | Quan Hoàng Bảy祠 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Quan Hoàng Bảy' với Hán tự '祠'. | クアン・ホアン・バイ祠 |
| `ko` | 🔵 LOW | `headings[11], blocks[20]` | Đền Quan Hoàng Bảy | Quan Hoàng Bảy 사당 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Quan Hoàng Bảy' với Hangul '사당'. | 꽌 호앙 바이 사당 |
| `zh` | 🔵 LOW | `headings[11], blocks[20]` | Đền Quan Hoàng Bảy | Quan Hoàng Bảy庙 | `mixed_script` | Trộn chữ Quốc ngữ có dấu 'Quan Hoàng Bảy' với Hán tự '庙'. | 关皇七庙 |
