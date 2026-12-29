# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/o-quy-ho-tu`

- **Route:** `/van-hoa/lai-chau/o-quy-ho-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/o-quy-ho-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__o-quy-ho-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/o-quy-ho-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/o-quy-ho-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/o-quy-ho-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/o-quy-ho-tu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/o-quy-ho-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/o-quy-ho-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/o-quy-ho-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | độ cao 2.035 m so với mực nước biển | 天门区域海拔2.035米 | `wrong_number` | Giữ nguyên dấu chấm phân cách hàng nghìn kiểu Việt Nam '2.035米' khiến tiếng Trung hiểu nhầm là 2,035 mét. | 天门区域海拔2035米 |
| `en` | 🟡 MEDIUM | `headings[9], blocks[15]` | Cầu Kính | Kính Bridge | `mistranslation` | Dịch nhầm danh từ chung 'Kính' (glass) trong 'Cầu Kính' thành tên riêng 'Kính Bridge'. | Glass Bridge |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[15]` | Cầu Kính | Kính橋 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (ガラス橋). | ガラス橋 |
| `ko` | 🟡 MEDIUM | `headings[13], blocks[19]` | Đền Hàng Phố | 하방포 사당 | `wrong_name` | Phiên âm sai tên 'Hàng Phố' thành '하방포' (Hạ Bàng Phố?). | 항포 사당 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[15]` | Cầu Kính | Kính 다리 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (유리 다리). | 유리 다리 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[15]` | Cầu Kính | Kính桥 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (玻璃桥). | 玻璃桥 |
