# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai`

- **Route:** `/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=39 | `array_index_shift` | Mảng blocks của de có 39 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=39 | `array_index_shift` | Mảng blocks của en có 39 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=39 | `array_index_shift` | Mảng blocks của es có 39 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=39 | `array_index_shift` | Mảng blocks của fr có 39 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=41 | `array_index_shift` | Mảng blocks của ja có 41 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=41 | `array_index_shift` | Mảng blocks của ko có 41 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | blocks length=40 | blocks length=41 | `array_index_shift` | Mảng blocks của zh có 41 phần tử, lệch so với vi (40 phần tử). **→ Gợi ý:** Đồng bộ lại số lượng và chỉ mục các phần tử trong mảng blocks với bản tiếng Việt. |
