# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/dong-thien-mon`

- **Route:** `/van-hoa/lai-chau/dong-thien-mon`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/dong-thien-mon
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__dong-thien-mon.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/dong-thien-mon | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/dong-thien-mon | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/dong-thien-mon | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/dong-thien-mon | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/dong-thien-mon | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/dong-thien-mon | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/dong-thien-mon | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi Temple | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Anh. | King Le Loi Temple |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi祠 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Nhật. | レ・ロイ王廟 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi 사당 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Hàn. | 레러이 왕 사당 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Đền thờ Vua Lê Lợi | thờ Vua Lê Lợi庙 | `leftover_vietnamese` | Từ 'thờ' (worship) bị sót lại bằng tiếng Việt trong tên tiếng Trung. | 黎利王祠 |
| `ko` | 🔵 LOW | `blocks[5]` | thuộc phường Đoàn Kết, tỉnh Lai Châu | 라이쩌우성 도안껫坊에 속한 | `mixed_script` | Trộn chữ Hán '坊' vào văn bản tiếng Hàn. | 라이쩌우성 도안껫동에 속한 |
