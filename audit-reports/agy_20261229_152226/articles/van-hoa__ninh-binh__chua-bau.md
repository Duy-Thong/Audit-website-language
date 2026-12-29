# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-bau`

- **Route:** `/van-hoa/ninh-binh/chua-bau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-bau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-bau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-bau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-bau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-bau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4,5,6,7,8,9]` | Chùa Bầu / làng Bầu / hồ Chùa Bầu | ầu寺 / ầu村 / ầu寺湖 | `corrupted_proper_name_mixed_script` | Tên riêng 'Bầu' bị mất chữ 'B' ở toàn bộ bài tiếng Trung (title, description, h1, headings, blocks), tạo thành chuỗi lỗi 'ầu寺', 'ầu村', 'ầu寺湖' trộn Latin có dấu với chữ Hán. | Thay 'ầu' bằng tên phiên âm/dịch chuẩn như '宝寺' (Bầu寺) hoặc 'Bầu寺' đồng bộ toàn bài. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | gắn với làng Bầu, xã Châu Cầu xưa | 옛 쩌우껌 사의 바우 마을과 관련이 있다 | `wrong_place_name_transliteration` | Địa danh 'Châu Cầu' bị phiên âm sai thành '쩌우껌' (Châu Cẩm/Cầm) thay vì '쩌우꺼우'. | 옛 쩌우꺼우 사의 바우 마을과 관련이 있다 |
