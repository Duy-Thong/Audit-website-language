# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-thap-thap`

- **Route:** `/van-hoa/gia-lai/chua-thap-thap`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-thap-thap
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-thap-thap.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-thap-thap | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-thap-thap | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-thap-thap | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-thap-thap | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-thap-thap | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-thap-thap | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-thap-thap | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[10], blocks[20]` | Chùa Tịnh Quang | 뚜이프억 사원 | `wrong_name` | Dịch sai tên chùa: 'Chùa Tịnh Quang' bị dịch thành '뚜이프억 사원' (Chùa Tuy Phước). **→ Gợi ý:** Sửa thành '띤꽝 사원' hoặc '정광사(Chùa Tịnh Quang)'. |
| `de` | 🟡 MEDIUM | `blocks[9]` | ban biển ngạch đề “Thập Tháp Di Đà Tự” cùng câu đối cho chùa | verlieh der Pagode eine Plakette mit der Aufschrift „Thập Tháp Di Đà Tự“ sowie ein Gegensatzpaar | `mistranslation` | 'câu đối' bị dịch sai thành 'Gegensatzpaar' (cặp từ trái nghĩa) thay vì câu đối thơ/liễn đối. **→ Gợi ý:** Sửa thành 'ein Spruchpaar' hoặc 'ein Paar paralleler Verse'. |
