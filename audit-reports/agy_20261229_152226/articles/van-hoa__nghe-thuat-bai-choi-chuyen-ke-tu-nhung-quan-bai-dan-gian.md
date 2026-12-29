# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian`

- **Route:** `/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to 'Vom Festvergnügen zur Kunst der volkstümlichen Aufführung') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to 'From festive amusement to the art of folk performance') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted, causing description to fall back to the first section. | Restore the translated lead paragraph at blocks[4] and update description accordingly. |
| `es` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to 'Del placer festivo al arte de la interpretación popular') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to "Du plaisir des fêtes à l'art de la représentation populaire") | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to '祭りの楽しみから民俗芸能の芸術へ') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to '축제의 즐거움에서 민속 공연 예술로') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Bài chòi là loại hình nghệ thuật dân gian đặc trưng của miền Trung... được UNESCO ghi danh năm 2017. | (Missing blocks[4]; blocks[4] jumps directly to '从节庆乐趣到民间表演艺术') | `omission_array_mismatch` | blocks has 21 items instead of 22: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `es` | 🔵 LOW | `title` | Toàn quốc | Todo el pais | `spelling_typo` | Missing accent mark on 'país' (written as 'pais'). | Change 'Todo el pais' to 'Todo el país'. |
