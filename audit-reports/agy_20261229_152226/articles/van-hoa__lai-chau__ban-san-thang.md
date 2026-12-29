# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-san-thang`

- **Route:** `/van-hoa/lai-chau/ban-san-thang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-san-thang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-san-thang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-san-thang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-san-thang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-san-thang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-san-thang | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-san-thang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-san-thang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-san-thang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description, headings[2..4], blocks[4..13]` | người Giáy / văn hóa Giáy / Phở Giáy | 岱依族 / 岱依文化 / 岱依米粉 | `cultural_error` | Dịch sai tên dân tộc 'Giáy' thành '岱依族' (dân tộc Tày) xuyên suốt toàn bài. | 热的族 (hoặc 热依族) / 热的文化 / 热的米粉 |
| `en` | 🟡 MEDIUM | `headings[8] / blocks[16]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu Museum | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch giữa cụm tiếng Anh. | Lai Chau Provincial Museum |
| `ja` | 🟡 MEDIUM | `headings[8] / blocks[16]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物館 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch và trộn chữ Latin có dấu với chữ Hán/Nhật (CJK). | ライチャウ省博物館 |
| `ko` | 🟡 MEDIUM | `headings[8] / blocks[16]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu 박물관 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch giữa cụm tiếng Hàn. | 라이쩌우성 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8] / blocks[16]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物馆 | `untranslated_term` | Sót từ tiếng Việt 'tỉnh' chưa dịch và trộn chữ Latin có dấu với chữ Hán (CJK). | 莱州省博物馆 |
| `ja` | 🔵 LOW | `headings[9] / blocks[17]` | Chùa Linh Sơn | Linh Sơn寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán/Nhật (CJK). | リンソン寺 |
| `zh` | 🔵 LOW | `headings[9] / blocks[17]` | Chùa Linh Sơn | Linh Sơn寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (CJK). | 灵山寺 |
