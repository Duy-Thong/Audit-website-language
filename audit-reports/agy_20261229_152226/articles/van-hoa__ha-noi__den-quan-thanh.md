# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-quan-thanh`

- **Route:** `/van-hoa/ha-noi/den-quan-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-quan-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-quan-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-quan-thanh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-quan-thanh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[4]` | Đền Quán Thánh (Trấn Vũ Quán) là một trong Thăng Long Tứ Trấn | クアンタイン寺（チャンバオ観）はタンロン四鎮の一つであり | `mistranslation` | Sai tên gọi lịch sử: 'Trấn Vũ Quán' bị phiên âm nhầm thành 'チャンバオ観' (Trấn Bảo Quán). **→ Gợi ý:** クアンタイン寺（チャンヴー観）はタンロン四鎮の一つであり |
| `zh` | 🟠 HIGH | `blocks[4]` | bên cửa ngõ phía nam Hồ Tây. | 西湖东南门户旁。 | `factual_error` | Dịch sai phương hướng địa lý: 'phía nam' (南) bị dịch thành '东南' (đông nam). **→ Gợi ý:** 西湖南门户旁。 |
