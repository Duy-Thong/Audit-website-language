# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo`

- **Route:** `/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của de (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của de cho khớp 36 phần tử với bản vi. |
| `de` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của de (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của de cho khớp 7 phần tử với bản vi. |
| `en` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của en (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của en cho khớp 36 phần tử với bản vi. |
| `en` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của en (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của en cho khớp 7 phần tử với bản vi. |
| `es` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của es (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của es cho khớp 36 phần tử với bản vi. |
| `es` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của es (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của es cho khớp 7 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của fr (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của fr cho khớp 36 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của fr (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của fr cho khớp 7 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của ja (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ja cho khớp 36 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của ja (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ja cho khớp 7 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của ko (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ko cho khớp 36 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của ko (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ko cho khớp 7 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `blocks` | blocks length=36 | blocks length=37 | `array_index_shift` | Số lượng phần tử mảng blocks của zh (37) không khớp với vi (36), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của zh cho khớp 36 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `headings` | headings length=7 | headings length=8 | `array_index_shift` | Số lượng phần tử mảng headings của zh (8) không khớp với vi (7), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của zh cho khớp 7 phần tử với bản vi. |
