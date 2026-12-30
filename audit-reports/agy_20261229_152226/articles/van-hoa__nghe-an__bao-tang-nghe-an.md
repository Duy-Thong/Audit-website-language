# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/bao-tang-nghe-an`

- **Route:** `/van-hoa/nghe-an/bao-tang-nghe-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/bao-tang-nghe-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__bao-tang-nghe-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/bao-tang-nghe-an | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/bao-tang-nghe-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/bao-tang-nghe-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/bao-tang-nghe-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Thành Vinh, tỉnh Nghệ An | 응에안성 타인빈坊 다오떤 거리 7번지와 10번지에 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn ('타인빈坊'). | Sửa thành '타인빈 프엉(phường)' hoặc '타인빈 동'. |
| `de` | 🟡 MEDIUM | `blocks[5]` | Tiền thân là Bảo tàng Nghệ An | Es ist der ehemalige Museum von Nghệ An | `grammar` | Sai giống danh từ tiếng Đức: 'Museum' là giống trung (das Museum), không dùng 'der ehemalige Museum'. | Sửa thành 'Es ist das ehemalige Museum von Nghệ An'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | Dao găm chuôi hình rắn ngậm chân voi | también cuenta con el Daga con mango en forma de serpiente | `grammar` | Sai giống danh từ tiếng Tây Ban Nha: 'Daga' là giống cái (la Daga), không dùng 'el Daga'. | Sửa thành 'la Daga con mango en forma de serpiente'. |
