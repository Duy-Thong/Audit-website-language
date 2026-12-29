# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac`

- **Route:** `/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của de (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của de cho khớp 24 phần tử với bản vi. |
| `en` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của en (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của en cho khớp 24 phần tử với bản vi. |
| `es` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của es (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của es cho khớp 24 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của fr (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của fr cho khớp 24 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của ja (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ja cho khớp 24 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của ko (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của ko cho khớp 24 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `blocks` | blocks length=24 | blocks length=23 | `array_index_shift` | Số lượng phần tử mảng blocks của zh (23) không khớp với vi (24), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng blocks của zh cho khớp 24 phần tử với bản vi. |
