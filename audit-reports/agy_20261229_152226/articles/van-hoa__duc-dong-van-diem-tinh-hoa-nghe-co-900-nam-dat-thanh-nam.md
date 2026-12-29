# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam`

- **Route:** `/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[19..23]` | Làng nghề đúc đồng Vạn Điểm tiếp tục duy trì và phát triển | (de blocks length = 24 vs vi = 23; index shifted from blocks[20]) | `index_shift` | Dư 1 phần tử trong mảng blocks (24 so với 23 của tiếng Việt), gây lệch chỉ số từ blocks[20] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 23 phần tử với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks[19..23]` | Làng nghề đúc đồng Vạn Điểm tiếp tục duy trì và phát triển | (es blocks length = 24 vs vi = 23; index shifted from blocks[20]) | `index_shift` | Dư 1 phần tử trong mảng blocks (24 so với 23 của tiếng Việt), gây lệch chỉ số từ blocks[20] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 23 phần tử với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks[19..23]` | Làng nghề đúc đồng Vạn Điểm tiếp tục duy trì và phát triển | (fr blocks length = 24 vs vi = 23; index shifted from blocks[20]) | `index_shift` | Dư 1 phần tử trong mảng blocks (24 so với 23 của tiếng Việt), gây lệch chỉ số từ blocks[20] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 23 phần tử với bản tiếng Việt. |
