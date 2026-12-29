# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`

- **Route:** `/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__suoi-vang-thac-tinh-yeu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Sa Pa, tỉnh Lào Cai | 라이쩌우성 사파시에 속한 | `wrong_name` | Dịch sai tên tỉnh 'tỉnh Lào Cai' thành '라이쩌우성' (tỉnh Lai Châu). | 라오까이성 사파방에 속한 |
| `ko` | 🟠 HIGH | `description` | thuộc địa bàn... | 라이쩌우성 사파 지역에 속합니다. | `wrong_name` | Ghi sai địa danh 'Sa Pa thuộc tỉnh Lai Châu' (Sa Pa thuộc tỉnh Lào Cai, và mâu thuẫn ngay với vế trước 'không thuộc tỉnh Lai Châu'). | 라오까이성 사파 지역에 속합니다. |
| `en` | 🟡 MEDIUM | `headings[9], blocks[17]` | Cầu Kính | Kính Bridge | `mistranslation` | Dịch nhầm danh từ chung 'Kính' (glass) trong 'Cầu Kính' thành tên riêng 'Kính Bridge'. | Glass Bridge |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Cầu Kính | Kính橋 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (ガラス橋). | ガラス橋 |
| `ko` | 🟡 MEDIUM | `headings[13], blocks[21]` | Đền Hàng Phố | 하방포 사당 | `wrong_name` | Phiên âm sai tên 'Hàng Phố' thành '하방포'. | 항포 사당 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[17]` | Cầu Kính | Kính 다리 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (유리 다리). | 유리 다리 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Cầu Kính | Kính桥 | `mistranslation` | Giữ nguyên 'Kính' như tên riêng thay vì dịch nghĩa 'Cầu Kính' (玻璃桥). | 玻璃桥 |
