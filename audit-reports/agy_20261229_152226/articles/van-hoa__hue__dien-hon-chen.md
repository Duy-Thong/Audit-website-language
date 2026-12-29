# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/dien-hon-chen`

- **Route:** `/van-hoa/hue/dien-hon-chen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/dien-hon-chen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__dien-hon-chen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/dien-hon-chen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/dien-hon-chen | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/dien-hon-chen | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/dien-hon-chen | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/dien-hon-chen | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/dien-hon-chen | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/dien-hon-chen | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[8], blocks[9], blocks[15]` | Minh Kính Đài | 민흥대 | `wrong_name` | 'Minh Kính Đài' bị phiên âm sai thành '민흥대' (Minh Hưng Đài); đúng phải là '민낀대'. | 민낀대 |
| `en` | 🟡 MEDIUM | `headings[5], blocks[20]` | Làng hương Thủy Xuân | hương Thủy Xuân Village | `leftover_vietnamese` | Từ tiếng Việt 'hương' (viết thường) bị sót lại chưa dịch trong cụm tên địa điểm tiếng Anh. | Thủy Xuân Incense Village |
| `es` | 🟡 MEDIUM | `blocks[6], blocks[7], blocks[10]` | điện trở thành... / xây dựng lại điện... | el điện se convirtió... / reconstruir el điện... | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'điện' trong câu tiếng Tây Ban Nha. | el templo |
| `es` | 🟡 MEDIUM | `blocks[8]` | nhiều bàn thờ và am nhỏ khác | muchos altares y pequeñas am | `leftover_vietnamese` | Sót danh từ chung tiếng Việt 'am' trong câu tiếng Tây Ban Nha. | pequeños santuarios |
| `ja` | 🟡 MEDIUM | `blocks[8]` | Chùa Thánh | タインティエン寺 | `wrong_name` | 'Chùa Thánh' bị phiên âm/dịch thừa thành 'タインティエン寺' (Thánh Thiên tự) thay vì 'タイン寺'. | タイン寺 |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[20]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `leftover_vietnamese` | Từ tiếng Việt 'hương' bị sót lại chưa dịch trong tên làng nghề tiếng Nhật. | トゥイスアン線香村 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Kim Long, thành phố Huế | 후에시 낌롱坊에 속해 있으며 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hangul). | 후에시 낌롱방에 속해 있으며 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[20]` | Làng hương Thủy Xuân | hương Thủy Xuân 마을 | `leftover_vietnamese` | Từ tiếng Việt 'hương' bị sót lại chưa dịch trong tên làng nghề tiếng Hàn. | 투이쑤언 향촌 |
| `zh` | 🟡 MEDIUM | `description, blocks[6], blocks[11], blocks[12]` | Thánh Mẫu Thiên Y A Na | 圣母女天依阿那 | `mistranslation` | Thừa chữ '女' trong danh xưng '圣母女天依阿那' so với bản gốc 'Thánh Mẫu Thiên Y A Na'. | 圣母天依阿那 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[20]` | Làng hương Thủy Xuân | hương Thủy Xuân村 | `leftover_vietnamese` | Từ tiếng Việt 'hương' bị sót lại chưa dịch trong tên làng nghề tiếng Trung. | 水春香村 |
