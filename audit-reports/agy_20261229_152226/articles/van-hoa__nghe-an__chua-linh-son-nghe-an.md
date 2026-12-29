# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-linh-son-nghe-an`

- **Route:** `/van-hoa/nghe-an/chua-linh-son-nghe-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-linh-son-nghe-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-linh-son-nghe-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-linh-son-nghe-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `headings[3]` | Chùa Linh Sơn nằm trong không gian văn hóa tâm linh Đền Cuông | La Pagoda Linh Sơn se encuentra en el espacio cultural y espiritual del Templo Đền Cương | `proper_noun` | Viết sai chính tả tên riêng 'Đền Cuông' thành 'Đền Cương' (lặp lại ở blocks[15], blocks[17]). | Sửa 'Đền Cương' thành 'Đền Cuông'. |
| `es` | 🟡 MEDIUM | `headings[5]` | Không gian thanh tịnh giữa núi rừng Mộ Dạ | Espacio sereno entre las montañas y bosques de Mô Đá | `proper_noun` | Viết sai dấu tên địa danh núi 'Mộ Dạ' thành 'Mô Đá' (lặp lại ở blocks[5], [7], [13], [15]). | Sửa 'Mô Đá' thành 'Mộ Dạ'. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | tạo thêm một điểm dừng chân cho du khách khi khám phá vùng đất An Châu. | 안쩌우 땅을 탐방할 때 관광객을 위한 또 하나의 들러리 장소를 만들어냅니다. | `mistranslation` | 'điểm dừng chân' bị dịch nhầm thành '들러리 장소' ('들러리' nghĩa là phù dâu/người làm nền). | Sửa '들러리 장소' thành '경유지' hoặc '쉬어가는 장소'. |
| `zh` | 🟡 MEDIUM | `headings[3]` | Chùa Linh Sơn nằm trong không gian văn hóa tâm linh Đền Cuông | 灵山寺位于公祠精神文化空间内 | `proper_noun` | Dịch sai tên riêng 'Đền Cuông' thành '公祠' (Công từ), làm mất tên địa danh (lặp lại ở blocks[15], blocks[17]). | Sửa '公祠' thành 'Cuông庙' hoặc '光祠' cho đồng nhất. |
