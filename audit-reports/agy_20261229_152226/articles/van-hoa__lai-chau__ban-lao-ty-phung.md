# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-lao-ty-phung`

- **Route:** `/van-hoa/lai-chau/ban-lao-ty-phung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-lao-ty-phung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-lao-ty-phung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-lao-ty-phung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-lao-ty-phung | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-lao-ty-phung | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-lao-ty-phung | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-lao-ty-phung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-lao-ty-phung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-lao-ty-phung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[12] / blocks[20]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu Museum | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch giữa cụm tiếng Anh. | Lai Chau Provincial Museum |
| `ja` | 🟡 MEDIUM | `headings[12] / blocks[20]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物館 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch và trộn chữ Latin có dấu với chữ Hán/Nhật (CJK). | ライチャウ省博物館 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Bản Lao Tỷ Phùng nằm tại phường Tân Phong, tỉnh Lai Châu | 반 라오 티 풍은 라이쩌우성 떤퐁坊에 위치하며 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 반 라오 티 풍은 라이쩌우성 떤퐁 프엉에 위치하며 |
| `ko` | 🟡 MEDIUM | `description` | Bản Lao Tỷ Phùng thuộc phường Tân Phong, tỉnh Lai Châu | 반 라오 티 풍은 라이쩌우성 떤퐁坊에 속해 있으며 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 반 라오 티 풍은 라이쩌우성 떤퐁 프엉에 속해 있으며 |
| `ko` | 🟡 MEDIUM | `headings[12] / blocks[20]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu 박물관 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch giữa cụm tiếng Hàn. | 라이쩌우성 박물관 |
| `zh` | 🟡 MEDIUM | `headings[12] / blocks[20]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物馆 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch và trộn chữ Latin có dấu với chữ Hán (CJK). | 莱州省博物馆 |
| `ja` | 🔵 LOW | `headings[11] / blocks[19]` | Chùa Linh Ứng Lai Châu | Linh Ứng Lai Châu寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán/Nhật (CJK). | ライチャウ・リンウン寺 |
| `zh` | 🔵 LOW | `headings[11] / blocks[19]` | Chùa Linh Ứng Lai Châu | Linh Ứng Lai Châu寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (CJK). | 莱州灵应寺 |
