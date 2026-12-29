# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh`

- **Route:** `/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[18..22]` | Nhắc đến Nam Định, nhiều người sẽ nghĩ ngay đến phở bò. | (de blocks length = 23 vs vi = 22; index shifted from blocks[18]) | `index_shift` | Dư 1 phần tử trong mảng blocks (23 so với 22 của tiếng Việt), gây lệch chỉ số từ blocks[18] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 22 phần tử với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks[18..22]` | Nhắc đến Nam Định, nhiều người sẽ nghĩ ngay đến phở bò. | (es blocks length = 23 vs vi = 22; index shifted from blocks[18]) | `index_shift` | Dư 1 phần tử trong mảng blocks (23 so với 22 của tiếng Việt), gây lệch chỉ số từ blocks[18] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 22 phần tử với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks[18..22]` | Nhắc đến Nam Định, nhiều người sẽ nghĩ ngay đến phở bò. | (fr blocks length = 23 vs vi = 22; index shifted from blocks[18]) | `index_shift` | Dư 1 phần tử trong mảng blocks (23 so với 22 của tiếng Việt), gây lệch chỉ số từ blocks[18] trở đi. **→ Gợi ý:** Kiểm tra và gộp/xóa phần tử dư để khớp 22 phần tử với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks[18]` | Nhắc đến Nam Định, nhiều người sẽ nghĩ ngay đến phở bò. | 昔日Nam Định粉 (zh blocks length = 21 vs vi = 22) | `index_shift` | Thiếu 1 phần tử trong mảng blocks (21 so với 22 của tiếng Việt), gây lệch chỉ số từ blocks[18] trở đi. **→ Gợi ý:** Bổ sung đoạn dịch còn thiếu để khớp 22 phần tử với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `headings` | (vi headings length = 7) | (zh headings length = 6) | `index_shift` | Thiếu 1 tiêu đề trong mảng headings (6 so với 7 của tiếng Việt). **→ Gợi ý:** Bổ sung tiêu đề còn thiếu để khớp 7 phần tử với bản tiếng Việt. |
