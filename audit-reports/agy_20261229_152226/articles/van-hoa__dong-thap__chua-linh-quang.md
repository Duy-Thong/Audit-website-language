# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-linh-quang`

- **Route:** `/van-hoa/dong-thap/chua-linh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-linh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-linh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-linh-quang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-linh-quang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-linh-quang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[10]` | những tên gọi như “Chùa Một Cột miền Tây” hay “Tây Thiên Nhất Trụ”. | 「メコンデルタの一柱寺」や「西天一流」などの名前でも言及されています。 | `sai thuật ngữ văn hóa` | 'Tây Thiên Nhất Trụ' (西天一柱 - một cột) bị dịch sai chữ Hán thành '西天一流' (Nhất Lưu). **→ Gợi ý:** Sửa '西天一流' thành '西天一柱'. |
| `ko` | 🟠 HIGH | `headings[2]` | Chùa Linh Quang, ngôi chùa Một Cột giữa miền Tây | 린광 사원, 미서부의 일주사 | `sai tên địa danh` | 'miền Tây' (Tây Nam Bộ) bị dịch thành '미서부' (trong tiếng Hàn '미서부' chỉ miền Tây nước Mỹ - 美西部); lặp lại ở blocks[4], blocks[10]. **→ Gợi ý:** Sửa '미서부' thành '메콩 삼각주' hoặc '남부 서부'. |
| `es` | 🟡 MEDIUM | `blocks[11]` | xây theo kiểu nhà rường 5 gian, 2 chái, có 64 cột | construido al estilo de casa comunal de 5 compartimentos, 2 alas, con 64 columnas | `sai thuật ngữ văn hóa` | 'nhà rường' (kiến trúc nhà gỗ truyền thống) bị dịch nhầm thành 'casa comunal' (đình làng). **→ Gợi ý:** Sửa 'casa comunal' thành 'casa tradicional de madera (nhà rường)'. |
| `es` | 🟡 MEDIUM | `blocks[11]` | Kết hợp với Liên Hoa Đài giữa hồ | Combinado con el Loto en el estanque | `thiếu ý` | Dịch thiếu chữ 'Đài' trong 'Liên Hoa Đài', chỉ còn 'el Loto' (hoa sen). **→ Gợi ý:** Sửa thành 'la Plataforma del Loto (Liên Hoa Đài)'. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | xây theo kiểu nhà rường 5 gian, 2 chái, có 64 cột | 5칸 2쪽의 집웅식으로 지어졌고, 64개의 기둥 | `dịch sai nghĩa` | 'nhà rường' bị dịch thành '집웅식', là từ sai chính tả/không có nghĩa trong tiếng Hàn. **→ Gợi ý:** Sửa thành '전통 목조 가옥(냐르엉) 양식으로'. |
