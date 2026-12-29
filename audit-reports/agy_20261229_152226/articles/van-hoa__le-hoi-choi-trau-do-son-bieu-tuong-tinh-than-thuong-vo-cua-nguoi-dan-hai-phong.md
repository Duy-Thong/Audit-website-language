# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong`

- **Route:** `/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[14]` | Những miếng đánh như hổ lao, cáng hầu, khóa sừng | 虎の突進、肩車、角のロックといった技は | `mistranslation_cultural_term` | Dịch sai nghĩa thuật ngữ 'cáng hầu' (miếng đánh hất/móc vào hầu đối thủ) thành '肩車' (cõng người trên vai). | 喉元を突き上げる技（cáng hầu） |
| `en` | 🟡 MEDIUM | `headings, blocks` | Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng | Đồ Sơn buffalo fighting festival - a symbol of the martial spirit of Hải Phòng residents | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng | Đồ Sơnの闘牛祭り - ハイフォン市民の尚武の精神を象徴する | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ko` | 🟡 MEDIUM | `headings, blocks` | Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng | 도선 투우 축제 - 하이퐁 주민의 상무정신을 상징하는 정신적 아이콘 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng | Đồ Sơn 斗牛节——海防市人民尚武精神的象征 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 21 vs 20) do lặp bản dịch thứ 2 của tiêu đề ở headings[1] và blocks[4] ngay sau h1 đã dịch. | Xóa phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
