# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong`

- **Route:** `/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[23], blocks[24]` | Ở Dạ Trạch... Câu lạc bộ Trống quân Dạ Trạch... đoàn rước Dạ Trạch | 在多罗，对唱的情歌... 多罗鼓军俱乐部... 当多罗的迎神队伍行至码头 | `mistranslation_proper_noun` | Dịch sai tên địa danh 'Dạ Trạch' thành '多罗' (Đa La) ở hai đoạn cuối, trong khi toàn bộ phần trên đều dịch đúng là '夜泽'. | 在夜泽... 夜泽鼓军俱乐部... 当夜泽的迎神队伍行至码头 |
| `en` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng | Chử Đồng Tử - Tiên Dung Festival: A Cultural Imprint on Both Banks of the Red River | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 25 vs 24) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng | チュ・ドン・トゥー・ティエン・ズン祭り：ホン川両岸の文化的痕跡 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 25 vs 24) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `ko` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng | 쯔동뜨-띠엔중 축제: 홍강 양안의 문화적 흔적 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 25 vs 24) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng | 渚童子—仙容节庆：红河两岸的文化印记 | `array_mismatch` | Lệch số phần tử (headings 5 vs 4, blocks 25 vs 24) do giữ h1 tiếng Việt ở headings[0]/blocks[2] và chèn thêm bản dịch tiêu đề ở headings[1]/blocks[4]. | Dịch trực tiếp headings[0] và blocks[2], bỏ phần tử tiêu đề lặp ở headings[1] và blocks[4]. |
