# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe`

- **Route:** `/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings, blocks` | thổ cẩm Hoa Tiến | 호아띠엔 화전 | `cultural_term_mistranslation` | Dịch sai hoàn toàn 'thổ cẩm' (vải dệt thổ cẩm) thành '화전' (bánh hoa/ruộng đốt nương). | Sửa '화전' thành '전통 직물' hoặc '토깜(전통 직조 직물)'. |
| `zh` | 🟠 HIGH | `title, description, h1, headings, blocks` | Thổ cẩm Hoa Tiến | 花进锦缎 / 花仙锦缎 / 和进土锦 | `proper_noun_mistranslation_inconsistency` | Tên làng 'Hoa Tiến' bị dịch thành 3 tên khác nhau trong cùng một bài ('花进', '花仙', '和进'), trong đó '花仙' (Hoa Tiên) là sai nghĩa. | Thống nhất dịch là '花进锦缎' xuyên suốt toàn bài. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | vỏ cây săng lẻ hoặc củ nâu... cánh kiến hay củ nâu | サンロン樹の樹皮やクヌギの根... ラックカイガラムシやクヌギの根 | `mistranslation` | 'củ nâu' (củ cây nâu dùng nhuộm vải) bị dịch sai thành 'クヌギの根' (rễ cây sồi kunugi). | Sửa thành 'ヤマイモの一種（クーナウ）の塊茎' hoặc phiên âm 'クーナウ（染料用の塊茎）'. |
| `ko` | 🟡 MEDIUM | `description, headings[0,1], blocks[2,4,5,7,9,10,20,21]` | đồng bào dân tộc Thái | 타이족 / 태족 | `inconsistency` | Dịch tên dân tộc Thái không nhất quán trong cùng một bài: lúc dùng '타이족', lúc dùng '태족'. | Thống nhất dùng '타이족' xuyên suốt toàn bài. |
| `ja` | 🔵 LOW | `headings, blocks` | Thổ cẩm Hoa Tiến - Sắc màu đại ngàn... | (headings 5 vs 4; blocks 23 vs 22: lặp 2 bản dịch khác nhau của tiêu đề ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Lặp tiêu đề với 2 bản dịch khác nhau ở headings[0..1] và blocks[2,4], làm lệch số phần tử so với bản tiếng Việt. | Chỉ giữ một tiêu đề thống nhất, đồng bộ số phần tử với bản tiếng Việt. |
| `ko` | 🔵 LOW | `headings, blocks` | Thổ cẩm Hoa Tiến - Sắc màu đại ngàn... | (headings 5 vs 4; blocks 23 vs 22: lặp 2 bản dịch khác nhau của tiêu đề ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Lặp tiêu đề với 2 bản dịch ('타이족' vs '태족') ở headings[0..1] và blocks[2,4], gây lệch độ dài mảng. | Chỉ giữ một tiêu đề thống nhất, đồng bộ số phần tử với bản tiếng Việt. |
| `zh` | 🔵 LOW | `headings, blocks` | Thổ cẩm Hoa Tiến - Sắc màu đại ngàn... | (headings 5 vs 4; blocks 23 vs 22: lặp 2 bản dịch khác nhau của tiêu đề ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Lặp tiêu đề với 2 bản dịch khác nhau ('花进锦缎' vs '花仙锦缎') ở headings[0..1] và blocks[2,4]. | Chỉ giữ một tiêu đề thống nhất, đồng bộ số phần tử với bản tiếng Việt. |
