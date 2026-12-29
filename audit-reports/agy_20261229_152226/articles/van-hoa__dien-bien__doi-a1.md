# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/doi-a1`

- **Route:** `/van-hoa/dien-bien/doi-a1`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/doi-a1
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__doi-a1.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/doi-a1 | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của de (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của de cho khớp 14 phần tử với bản vi. |
| `en` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của en (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của en cho khớp 14 phần tử với bản vi. |
| `es` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của es (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của es cho khớp 14 phần tử với bản vi. |
| `fr` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của fr (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của fr cho khớp 14 phần tử với bản vi. |
| `ja` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của ja (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ja cho khớp 14 phần tử với bản vi. |
| `ko` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của ko (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của ko cho khớp 14 phần tử với bản vi. |
| `zh` | 🟠 HIGH | `headings` | headings length=14 | headings length=15 | `array_index_shift` | Số lượng phần tử mảng headings của zh (15) không khớp với vi (14), gây lệch chỉ số mảng. **→ Gợi ý:** Đồng bộ lại mảng headings của zh cho khớp 14 phần tử với bản vi. |
| `en` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ Temple | `proper_noun_truncated` | Tên riêng địa danh bị cắt mất chữ Đền ở đầu và ghép nửa vời với từ chỉ loại (Temple/祠/사당/庙). **→ Gợi ý:** Dịch đầy đủ hoặc giữ nguyên Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ祠 | `proper_noun_truncated` | Tên riêng địa danh bị cắt mất chữ Đền ở đầu và ghép nửa vời với từ chỉ loại (Temple/祠/사당/庙). **→ Gợi ý:** Dịch đầy đủ hoặc giữ nguyên Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ. |
| `ko` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ 사당 | `proper_noun_truncated` | Tên riêng địa danh bị cắt mất chữ Đền ở đầu và ghép nửa vời với từ chỉ loại (Temple/祠/사당/庙). **→ Gợi ý:** Dịch đầy đủ hoặc giữ nguyên Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ. |
| `zh` | 🟡 MEDIUM | `headings[9]` | Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ | thờ Liệt sĩ tại Chiến trường Điện Biên Phủ庙 | `proper_noun_truncated` | Tên riêng địa danh bị cắt mất chữ Đền ở đầu và ghép nửa vời với từ chỉ loại (Temple/祠/사당/庙). **→ Gợi ý:** Dịch đầy đủ hoặc giữ nguyên Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ. |
