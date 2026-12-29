# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu`

- **Route:** `/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[4], blocks[11]` | ...đặt quốc hiệu Đại Cồ Việt... | ...국호를 대꾸엣(Đại Cồ Việt)으로 정하고... | `historical_name_error` | Phiên âm sai quốc hiệu 'Đại Cồ Việt' thành '대꾸엣' (thiếu hẳn âm Cồ và Việt). | 다이꼬비엣(Đại Cồ Việt) |
| `ko` | 🟡 MEDIUM | `blocks[6]` | ...với mặt bằng kiến trúc “nội công ngoại quốc”... | ...‘내궁외국(內公外國)’ 건축 평면을 가지고 있고... | `cultural_term_mistranslation` | Chú thích sai chữ Hán của 'nội công ngoại quốc' thành '내궁외국(內公外國)' (đúng là chữ 工, không phải 宮/公). | 내공외국(內工外國) |
| `ko` | 🟡 MEDIUM | `description, blocks[4], blocks[11]` | Cố đô Hoa Lư hiện thuộc phường Tây Hoa Lư... | 호아루 고도는 현재 닌빈성 떠이호아루坊에 속해 있으며... | `mixed_script` | Trộn ký tự Hán '坊' trực tiếp vào văn bản Hangul ('떠이호아루坊') không có ngoặc. | 떠이호아루동(또는 떠이호아루 방) |
| `zh` | 🟡 MEDIUM | `blocks[7]` | ...như Chùa Nhất Trụ, Chùa và động Am Tiên... | ...如一柱寺、仙安寺及仙安洞... | `proper_name_error` | Dịch sai tên 'Chùa và động Am Tiên' thành '仙安寺及仙安洞' (nhầm 'Am Tiên' thành 'Tiên An'). | 仙庵寺及仙庵洞（或庵仙寺及庵仙洞） |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[21]` | Phủ Giầy | 府秧 | `proper_name_error` | Dịch sai tên địa danh 'Phủ Giầy' thành '府秧'. | 府鞋（或府仪） |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Non Nước | 水山寺 | `proper_name_error` | Đảo ngược trật tự chữ Hán của 'Chùa Non Nước' thành '水山寺' (đúng là 山水寺). | 山水寺 |
