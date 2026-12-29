# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/to-dinh-buu-thanh`

- **Route:** `/van-hoa/ho-chi-minh/to-dinh-buu-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/to-dinh-buu-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__to-dinh-buu-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/to-dinh-buu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[10]` | và bảo tháp cửu trùng thờ Ngọc Xá Lợi Phật. | et le stupa à neuf étages abritant les reliques du Bouddha Ngọc Xá Lợi. | `mistranslation` | 'Ngọc Xá Lợi Phật' là xá lợi quý của Đức Phật, nhưng bản dịch lại hiểu nhầm 'Ngọc Xá Lợi' là tên một vị Phật. | et le stupa à neuf étages abritant les précieuses reliques du Bouddha. |
| `ko` | 🟡 MEDIUM | `description, blocks[8]` | và 5 tháp cổ bằng đá ong | 과 5개의 옹기석 고탑이 남아 있어 | `mistranslation` | 'Đá ong' (laterite) bị dịch sai theo âm thành '옹기석' (đá làm chum vại/sành sứ). | 과 5개의 라테라이트(홍토석) 고탑이 남아 있어 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Tổ đình Bửu Thạnh do Tổ sư Tiên Hiền khai sơn năm 1801 | 宝盛祖庭由祖师先贤于1801年在昔日嘉定所属的隆长地区开山创建。 | `wrong_proper_name` | Pháp danh riêng 'Tiên Hiền' bị dịch thành danh từ chung '先贤' (tiền hiền/bậc hiền triết xưa), làm mất tên nhân vật. | 宝盛祖庭由先贤祖师（Tiên Hiền）于1801年在昔日嘉定所属的隆长地区开山创建。 |
