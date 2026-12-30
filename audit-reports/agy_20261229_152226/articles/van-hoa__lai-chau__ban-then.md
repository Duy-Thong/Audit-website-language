# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/ban-then`

- **Route:** `/van-hoa/lai-chau/ban-then`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/ban-then
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__ban-then.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-then | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/ban-then | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/ban-then | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/ban-then | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-then | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/ban-then | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/ban-then | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[2..4], blocks[5,7,8,10,11]` | người Giáy | 岱依人 / 岱依族 | `cultural_term_error` | Dịch nhầm dân tộc Giáy thành '岱依族' (dân tộc Tày). Tên đúng trong tiếng Trung là 热依族. | 热依族 / 热依人 |
| `fr` | 🔵 LOW | `blocks[8]` | Gắn với kiến trúc nhà ở là nghề mộc truyền thống của người dân địa phương. | Lié à l'architecture de l'habitat, le métier traditionnel de menuisier des habitants locaux. | `grammar` | Câu thiếu động từ chính (câu cụt). | À l'architecture de l'habitat est lié le métier traditionnel de menuisier des habitants locaux. |
