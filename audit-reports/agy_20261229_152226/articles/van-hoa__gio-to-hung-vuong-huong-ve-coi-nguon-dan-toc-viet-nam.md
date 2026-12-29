# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam`

- **Route:** `/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `en` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `en` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Extra duplicated/untranslated heading at index 0 shifts all subsequent headings by 1. **→ Gợi ý:** Remove the extra heading at index 0 so headings length matches vi (4). |
| `es` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `fr` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `ja` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `ja` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Extra duplicated/untranslated heading at index 0 shifts all subsequent headings by 1. **→ Gợi ý:** Remove the extra heading at index 0 so headings length matches vi (4). |
| `ko` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `ko` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Extra duplicated/untranslated heading at index 0 shifts all subsequent headings by 1. **→ Gợi ý:** Remove the extra heading at index 0 so headings length matches vi (4). |
| `zh` | 🟠 HIGH | `blocks` | 25 items | 26 items | `array_length_mismatch` | blocks array has 26 elements instead of 25. **→ Gợi ý:** Align blocks array length with vi (25). |
| `zh` | 🟠 HIGH | `headings` | 4 items | 5 items | `index_shift` | Extra duplicated/untranslated heading at index 0 shifts all subsequent headings by 1. **→ Gợi ý:** Remove the extra heading at index 0 so headings length matches vi (4). |
| `zh` | 🟡 MEDIUM | `headings[3]` | Những nghi lễ và hoạt động văn hóa... | 雄王祠节中独特的礼仪与文化 activity | `mixed_script` | English word activity leaked into Chinese heading. **→ Gợi ý:** Replace activity with 活动. |
