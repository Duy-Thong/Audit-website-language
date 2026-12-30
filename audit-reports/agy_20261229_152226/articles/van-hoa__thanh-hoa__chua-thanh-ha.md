# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-thanh-ha`

- **Route:** `/van-hoa/thanh-hoa/chua-thanh-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-thanh-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-thanh-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-thanh-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-thanh-ha | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-thanh-ha | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[2], blocks[5,7,14]` | xứ Thanh | 乂安大地 / 乂安地区 / 乂安佛教 | `wrong_place_name` | Sai địa danh nghiêm trọng: 'xứ Thanh' (Thanh Hóa) bị dịch nhầm thành '乂安' (Nghệ An) ở 4 vị trí trong bài. | Sửa '乂安' thành '清化' ở tất cả các vị trí tương ứng. |
| `zh` | 🟠 HIGH | `title, h1, headings[0,2], blocks[2,4,5,7,8,10,13,14]` | Chùa Thanh Hà | 清化寺 | `wrong_entity_name` | Dịch sai tên chùa xuyên suốt toàn bài: 'Chùa Thanh Hà' bị dịch nhầm thành '清化寺' (Chùa Thanh Hóa). | Đổi tất cả '清化寺' thành '清河寺'. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | chùa Thanh Hà ban đầu được tạo dựng bên bờ sông Nhà Lê | 타인하 사원은 처음에 녀호아 레 강 기슭에 세워졌습니다. | `transliteration_error` | Tên sông 'Nhà Lê' bị phiên âm sai/lỗi thành '녀호아 레 강' (giống 'nhờ hoa lê'). | Sửa thành '냐레 강' hoặc '냐레(Nhà Lê) 강'. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | phong cách chùa cổ truyền thống vùng châu thổ Bắc Bộ | 融合了北部湾传统古寺风格 | `wrong_place_name` | Dịch sai địa danh: 'châu thổ Bắc Bộ' (Đồng bằng Bắc Bộ) bị dịch thành '北部湾' (Vịnh Bắc Bộ). | Sửa '北部湾' thành '北部三角洲' hoặc '北部平原'. |
