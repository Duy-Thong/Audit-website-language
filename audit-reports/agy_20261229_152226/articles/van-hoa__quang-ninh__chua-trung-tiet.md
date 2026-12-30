# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-trung-tiet`

- **Route:** `/van-hoa/quang-ninh/chua-trung-tiet`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-trung-tiet
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-trung-tiet.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-trung-tiet | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-trung-tiet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-trung-tiet | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-trung-tiet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-trung-tiet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-trung-tiet | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-trung-tiet | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[11]` | 7 gian tiền đường và 3 gian thượng điện | 7 Joche der tiền đường und 3 Joche der thượng điện | `untranslated_term` | Để sót hai thuật ngữ kiến trúc tiếng Việt "tiền đường" và "thượng điện" chưa dịch trong câu tiếng Đức. | 7 Joche der Vorhalle und 3 Joche des oberen Heiligtums |
| `fr` | 🟡 MEDIUM | `blocks[11]` | 7 gian tiền đường và 3 gian thượng điện | 7 travées de tiền đường et 3 travées de thượng điện | `untranslated_term` | Để sót hai thuật ngữ kiến trúc tiếng Việt "tiền đường" và "thượng điện" chưa dịch trong câu tiếng Pháp. | 7 travées de hall avant et 3 travées de sanctuaire supérieur |
| `ja` | 🟡 MEDIUM | `headings[7], headings[9], blocks[14], blocks[16]` | Đền An Sinh / Chùa Quỳnh Lâm | An Sinh祠 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Nhật. | アンシン祠 / クインラム寺 |
| `ko` | 🟡 MEDIUM | `description` | thôn Nghĩa Hưng | 안신 사 Nghĩa Hưng 마을에 위치하며 | `leftover_vietnamese` | Để sót tên địa danh tiếng Việt có dấu "Nghĩa Hưng" trong câu tiếng Hàn. | 응이어흥 마을 |
| `ko` | 🟡 MEDIUM | `headings[7], headings[9], blocks[14], blocks[16]` | Đền An Sinh / Chùa Quỳnh Lâm | An Sinh 사당 / Quỳnh Lâm 사찰 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hangul trong bản tiếng Hàn. | 안신 사당 / 꾸인럼 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7], headings[9], blocks[14], blocks[16]` | Đền An Sinh / Chùa Quỳnh Lâm | An Sinh庙 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Trung. | 安生庙 / 琼林寺 |
