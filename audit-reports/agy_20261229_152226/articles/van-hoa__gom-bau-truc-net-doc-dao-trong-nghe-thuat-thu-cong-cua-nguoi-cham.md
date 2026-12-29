# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham`

- **Route:** `/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | 24 items | 20 items | `array_length_mismatch` | blocks array has 20 elements instead of 24 (missing content blocks). **→ Gợi ý:** Restore missing blocks so length matches vi (24). |
| `de` | 🟠 HIGH | `headings` | 4 items | 6 items | `index_shift` | Extra UI headings (Informations, Découvrir davantage...) shift headings array. **→ Gợi ý:** Remove extra headings so length matches vi (4). |
| `en` | 🟠 HIGH | `blocks` | 24 items | 25 items | `array_length_mismatch` | blocks array has 25 elements instead of 24. **→ Gợi ý:** Align blocks array length with vi (24). |
| `en` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Duplicated first heading shifts all subsequent headings by 1. **→ Gợi ý:** Remove duplicated heading so headings length matches vi (4). |
| `es` | 🟠 HIGH | `blocks` | 24 items | 20 items | `array_length_mismatch` | blocks array has 20 elements instead of 24 (missing content blocks). **→ Gợi ý:** Restore missing blocks so length matches vi (24). |
| `es` | 🟠 HIGH | `headings` | 4 items | 6 items | `index_shift` | Extra UI headings (Informations, Découvrir davantage...) shift headings array. **→ Gợi ý:** Remove extra headings so length matches vi (4). |
| `fr` | 🟠 HIGH | `blocks` | 24 items | 20 items | `array_length_mismatch` | blocks array has 20 elements instead of 24 (missing content blocks). **→ Gợi ý:** Restore missing blocks so length matches vi (24). |
| `fr` | 🟠 HIGH | `headings` | 4 items | 6 items | `index_shift` | Extra UI headings (Informations, Découvrir davantage...) shift headings array. **→ Gợi ý:** Remove extra headings so length matches vi (4). |
| `ko` | 🟠 HIGH | `blocks` | 24 items | 25 items | `array_length_mismatch` | blocks array has 25 elements instead of 24. **→ Gợi ý:** Align blocks array length with vi (24). |
| `ko` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Duplicated first heading shifts all subsequent headings by 1. **→ Gợi ý:** Remove duplicated heading so headings length matches vi (4). |
| `zh` | 🟠 HIGH | `blocks` | 24 items | 25 items | `array_length_mismatch` | blocks array has 25 elements instead of 24. **→ Gợi ý:** Align blocks array length with vi (24). |
| `zh` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Duplicated first heading shifts all subsequent headings by 1. **→ Gợi ý:** Remove duplicated heading so headings length matches vi (4). |
