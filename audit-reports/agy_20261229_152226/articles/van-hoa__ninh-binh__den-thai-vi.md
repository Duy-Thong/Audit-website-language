# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/den-thai-vi`

- **Route:** `/van-hoa/ninh-binh/den-thai-vi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/den-thai-vi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__den-thai-vi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/den-thai-vi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/den-thai-vi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | không gian lịch sử Hành cung Vũ Lâm và Quần thể danh thắng Tràng An. | 쭝안 명승지와 하인궁 부럼 역사 공간 내에 위치한다. | `wrong_place_name` | 'Tràng An' was mistransliterated as '쭝안' (Trung An) instead of '짱안' (also in blocks[4]). | 짱안 명승지와 하인궁 부럼 역사 공간 내에 위치한다. |
