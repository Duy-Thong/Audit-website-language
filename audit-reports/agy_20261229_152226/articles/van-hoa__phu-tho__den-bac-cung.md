# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-bac-cung`

- **Route:** `/van-hoa/phu-tho/den-bac-cung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-bac-cung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-bac-cung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-bac-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-bac-cung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-bac-cung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-bac-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-bac-cung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-bac-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-bac-cung | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description / blocks[4]` | Đền Bắc Cung, còn gọi là Đền Thính | 北宮殿は別名丁殿とも呼ばれ | `mistranslation_proper_noun` | Dịch sai tên 'Đền Thính' thành '丁殿' (Đinh điện). | Sửa thành 'ティン殿' (hoặc 'ティン・デン'). |
| `ko` | 🟠 HIGH | `description / blocks[4]` | Đền Bắc Cung, còn gọi là Đền Thính | 박궁 사당은 딘 사당이라고도 불리며 | `mistranslation_proper_noun` | Phiên âm sai tên 'Đền Thính' thành '딘 사당' (Đinh/Đình). | Sửa thành '틴 사당'. |
| `es` | 🔵 LOW | `blocks[9]` | các hoạt động có thể kéo dài trong nhiều ngày của tháng Giêng. | las actividades pueden prolongarse durante varios días del mes de Giêng. | `untranslated_word` | Sót từ tiếng Việt 'Giêng' chưa dịch trong câu tiếng Tây Ban Nha. | Sửa thành 'del primer mes lunar'. |
| `fr` | 🔵 LOW | `blocks[9]` | các hoạt động có thể kéo dài trong nhiều ngày của tháng Giêng. | les activités peuvent s'étendre sur plusieurs jours du mois de Giêng. | `untranslated_word` | Sót từ tiếng Việt 'Giêng' chưa dịch trong câu tiếng Pháp. | Sửa thành 'du premier mois lunaire'. |
