# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-con`

- **Route:** `/van-hoa/nghe-an/den-con`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-con
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-con.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-con | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-con | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-con | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-con | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-con | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-con | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-con | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[2], headings[3], headings[5], blocks[4], blocks[7], blocks[15]` | Tín ngưỡng thờ Tứ vị Thánh Nương bên cửa biển | Der Glaube an die Vier Heiligen Damen an der Meerenge | `mistranslation` | 'Cửa biển' (cửa sông đổ ra biển/hải khẩu) bị dịch sai nghĩa thành 'Meerenge' (eo biển). | Thay 'Meerenge' bằng 'Meeresmündung' hoặc 'Flussmündung'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Đền Cờn nằm tại phường Quỳnh Mai, tỉnh Nghệ An... | 던 껀 사원은 응에안성 꾸인마이坊에 위치하며... | `mixed_script` | Từ 'phường' bị dịch thành chữ Hán '坊' trộn lẫn trong câu tiếng Hàn. | Sửa '꾸인마이坊' thành '꾸인마이동' hoặc '꾸인마이 프엉'. |
