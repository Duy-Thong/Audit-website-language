# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-bac-cung`

- **Route:** `/van-hoa/phu-tho/den-bac-cung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-bac-cung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-bac-cung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-bac-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-bac-cung | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-bac-cung | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-bac-cung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-bac-cung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-bac-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-bac-cung | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings / blocks` | 12 headings / 23 blocks (có 8 địa điểm gần đây) | 7 headings / 18 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây ở cuối cả headings và blocks: Đình Hương Canh, Chùa Hà Tiên, Thành cổ Sơn Tây, Đình Tây Đằng, Làng cổ Đường Lâm. | Bổ sung đầy đủ 5 địa điểm gần đây còn thiếu vào cuối headings và blocks. |
| `ja` | 🟠 HIGH | `description / blocks[4]` | Đền Bắc Cung, còn gọi là Đền Thính | 北宮殿は別名丁殿とも呼ばれ | `mistranslation_proper_noun` | Dịch sai tên 'Đền Thính' thành '丁殿' (Đinh điện). | Sửa thành 'ティン殿' (hoặc 'ティン・デン'). |
| `ko` | 🟠 HIGH | `description / blocks[4]` | Đền Bắc Cung, còn gọi là Đền Thính | 박궁 사당은 딘 사당이라고도 불리며 | `mistranslation_proper_noun` | Phiên âm sai tên 'Đền Thính' thành '딘 사당' (Đinh/Đình). | Sửa thành '틴 사당'. |
| `ja` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Đình Thổ Tang / Chùa Tích Sơn / Đền Ngự Dội | Thổ Tang亭 / Tích Sơn寺 / Ngự Dội祠 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán (亭, 寺, 祠) trong mục địa điểm gần đây. | Chuyển sang Katakana hoặc Hán tự tiếng Nhật nhất quán. |
| `ko` | 🟡 MEDIUM | `headings[11] / blocks[22]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `mistranslation_proper_noun` | Phiên âm sai địa danh 'Đường Lâm' thành '동라암' (Đông La Am). | Sửa thành '드엉럼 고대 마을'. |
| `ko` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Đình Thổ Tang / Chùa Tích Sơn / Đền Ngự Dội | Thổ Tang 정자 / Tích Sơn 사찰 / Ngự Dội 사당 | `mixed_script` | Trộn tên tiếng Việt có dấu với Hangul trong mục địa điểm gần đây. | Phiên âm sang Hangul nhất quán (토땅 사당 / 틱선 사찰 / 응으조이 사당). |
| `zh` | 🟡 MEDIUM | `headings[4..6] / blocks[15..17]` | Đình Thổ Tang / Chùa Tích Sơn / Đền Ngự Dội | Thổ Tang古亭 / Tích Sơn寺 / Ngự Dội庙 | `mixed_script` | Trộn tên tiếng Việt có dấu với chữ Hán trong mục địa điểm gần đây. | Dịch hoàn toàn sang chữ Hán (土唐古亭 / 积山寺 / 御濑庙). |
| `es` | 🔵 LOW | `blocks[9]` | các hoạt động có thể kéo dài trong nhiều ngày của tháng Giêng. | las actividades pueden prolongarse durante varios días del mes de Giêng. | `untranslated_word` | Sót từ tiếng Việt 'Giêng' chưa dịch trong câu tiếng Tây Ban Nha. | Sửa thành 'del primer mes lunar'. |
| `fr` | 🔵 LOW | `blocks[9]` | các hoạt động có thể kéo dài trong nhiều ngày của tháng Giêng. | les activités peuvent s'étendre sur plusieurs jours du mois de Giêng. | `untranslated_word` | Sót từ tiếng Việt 'Giêng' chưa dịch trong câu tiếng Pháp. | Sửa thành 'du premier mois lunaire'. |
