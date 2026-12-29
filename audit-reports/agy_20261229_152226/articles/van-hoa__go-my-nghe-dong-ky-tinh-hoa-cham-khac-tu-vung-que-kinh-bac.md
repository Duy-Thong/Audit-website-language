# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac`

- **Route:** `/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | 21 items | 22 items | `array_length_mismatch` | blocks array has 22 elements instead of 21. **→ Gợi ý:** Align blocks array length with vi (21). |
| `en` | 🟠 HIGH | `blocks` | 21 items | 20 items | `array_length_mismatch` | blocks array has 20 elements instead of 21. **→ Gợi ý:** Align blocks array length with vi (21). |
| `en` | 🟠 HIGH | `headings` | 5 items | 4 items | `index_shift` | headings has 4 elements instead of 5 (vi has duplicated first heading), causing index shift. **→ Gợi ý:** Align headings array length with vi (5). |
| `es` | 🟠 HIGH | `blocks` | 21 items | 22 items | `array_length_mismatch` | blocks array has 22 elements instead of 21. **→ Gợi ý:** Align blocks array length with vi (21). |
| `fr` | 🟠 HIGH | `blocks` | 21 items | 22 items | `array_length_mismatch` | blocks array has 22 elements instead of 21. **→ Gợi ý:** Align blocks array length with vi (21). |
| `zh` | 🟠 HIGH | `blocks` | 21 items | 20 items | `array_length_mismatch` | blocks array has 20 elements instead of 21. **→ Gợi ý:** Align blocks array length with vi (21). |
| `zh` | 🟠 HIGH | `headings` | 5 items | 4 items | `index_shift` | headings has 4 elements instead of 5 (vi has duplicated first heading), causing index shift. **→ Gợi ý:** Align headings array length with vi (5). |
