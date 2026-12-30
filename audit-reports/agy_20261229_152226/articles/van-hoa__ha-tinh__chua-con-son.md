# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-con-son`

- **Route:** `/van-hoa/ha-tinh/chua-con-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-con-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-con-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-con-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-con-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-con-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-con-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-con-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-con-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Ngôi chùa cổ gần 600 năm tuổi dưới chân núi Thiên Nhẫn | ティエンニャン山の麓にある樹齢600年の古寺で | `mistranslation` | Dùng từ '樹齢600年' (tuổi thọ của cây) để chỉ tuổi của ngôi chùa. | Đổi thành '約600年の歴史を持つ古寺で'. |
| `de` | 🟡 MEDIUM | `description` | gắn liền với Danh nhân văn hóa Nguyễn Trãi | die mit dem Kulturgröße Nguyễn Trãi | `grammar` | Sai giống mạo từ tiếng Đức: 'Kulturgröße' là giống cái (die), ở cách Dativ phải dùng 'der', không phải 'dem'. | Sửa 'mit dem Kulturgröße' thành 'mit der Kulturgröße'. |
| `es` | 🟡 MEDIUM | `blocks[5], blocks[11]` | vùng trung du | de la región del midland | `mixed_language` | Sót từ tiếng Anh 'midland' trong câu tiếng Tây Ban Nha. | Đổi thành 'de la región de tierras medias' hoặc 'de la región montañosa media'. |
| `ko` | 🔵 LOW | `title` | Chùa Côn Sơn - Hà Tĩnh \| Deep Culture | 꼰선 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
