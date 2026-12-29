# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac`

- **Route:** `/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của de (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của de cho khớp 58 phần tử với bản vi. |
| `de` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của de (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của de cho khớp 10 phần tử với bản vi. |
| `en` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của en (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của en cho khớp 58 phần tử với bản vi. |
| `en` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của en (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của en cho khớp 10 phần tử với bản vi. |
| `es` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của es (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của es cho khớp 58 phần tử với bản vi. |
| `es` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của es (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của es cho khớp 10 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của fr (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của fr cho khớp 58 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của fr (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của fr cho khớp 10 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của ja (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ja cho khớp 58 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của ja (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ja cho khớp 10 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của ko (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ko cho khớp 58 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của ko (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ko cho khớp 10 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `blocks` | blocks length=58 | blocks length=59 | `array_index_shift` | Số lượng phần tử mảng blocks của zh (59) không khớp với vi (58), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của zh cho khớp 58 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `headings` | headings length=10 | headings length=11 | `array_index_shift` | Số lượng phần tử mảng headings của zh (11) không khớp với vi (10), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của zh cho khớp 10 phần tử với bản vi. |
