# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/quan-the-danh-thang-trang-an`

- **Route:** `/van-hoa/ninh-binh/quan-the-danh-thang-trang-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/quan-the-danh-thang-trang-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__quan-the-danh-thang-trang-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[4]` | ở rìa phía Nam đồng bằng sông Hồng | am südlichen Rand des Red-Fluss-Deltas | `mistranslation` | 'Red-Fluss' pha trộn tiếng Anh ('Red') và tiếng Đức ('Fluss') thay vì 'Roter Fluss'. | am südlichen Rand des Deltas des Roten Flusses |
| `ja` | 🔵 LOW | `blocks[4], blocks[10]` | Quần thể danh thắng Tràng An nằm tại... / ...giá trị di sản. | 「チャンアン景勝地群は... / ...バランスを図っています。」 | `formatting_error` | Cặp ngoặc kép 「」 thừa bao quanh toàn bộ thân bài. | Bỏ dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[10] |
| `zh` | 🔵 LOW | `blocks[8]` | Hoa Lư được chọn làm kinh đô của Đại Cồ Việt vào thế kỷ X | 10世纪，在华闾，华闾被选为大瞿越的都城 | `duplication` | Lặp cụm từ '在华闾，华闾'. | 10世纪，华闾被选为大瞿越的都城 |
