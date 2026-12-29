# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/dong-thien-duong`

- **Route:** `/van-hoa/lai-chau/dong-thien-duong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/dong-thien-duong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__dong-thien-duong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/dong-thien-duong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/dong-thien-duong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/dong-thien-duong | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/dong-thien-duong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/dong-thien-duong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/dong-thien-duong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/dong-thien-duong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | tỉnh Lai Châu ... Động Thiên Đường Lai Châu | 라오까이성 도안껫坊에 ... 라오까이 동티엔드엉 동굴은 | `wrong_place_name` | Dịch sai 'tỉnh Lai Châu' và 'Lai Châu' thành '라오까이성'/'라오까이' (Lào Cai), đồng thời trộn chữ Hán '坊'. | 라이쩌우성 도안껫동에 ... 라이쩌우 동티엔드엉 동굴은 |
| `ko` | 🟠 HIGH | `description` | gần trung tâm thành phố Lai Châu | 라오까이시 중심에서 가까운 | `wrong_place_name` | Dịch sai tên thành phố 'Lai Châu' thành '라오까이시' (thành phố Lào Cai). | 라이쩌우시 중심에서 가까운 |
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi Temple | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Anh. | King Le Loi Temple |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi祠 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Nhật. | レ・ロイ王廟 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi 사당 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Hàn. | 레러이 왕 사당 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi庙 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Trung. | 黎利王祠 |
