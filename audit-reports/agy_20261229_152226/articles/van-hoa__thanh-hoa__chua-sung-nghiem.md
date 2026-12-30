# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-sung-nghiem`

- **Route:** `/van-hoa/thanh-hoa/chua-sung-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-sung-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-sung-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-sung-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-sung-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-sung-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-sung-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-sung-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-sung-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-sung-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[11]` | Hệ thống thờ tự của chùa gồm ba cung Đệ nhất, Đệ nhị và Đệ tam. | Das Kultursystem der Pagode umfasst drei Heiligtümer: Đệ nhất, Đệ nhị und Đệ tam. | `mistranslation` | Dịch 'Hệ thống thờ tự' thành 'Kultursystem' (hệ thống văn hóa) thay vì 'Kultsystem' hoặc 'Verehrungssystem' (hệ thống thờ cúng). | Sửa 'Kultursystem' thành 'Kultsystem' hoặc 'Verehrungssystem'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Tăng Phúc / Đền Bà Triệu / Chùa Lại Thành | Tăng Phúc寺 / Bà Triệu祠 / Lại Thành寺 | `mixed_script_untranslated` | Các địa danh lân cận giữ nguyên tiếng Việt có dấu ghép với hậu tố chữ Hán (寺, 祠) trong bản tiếng Nhật. | Phiên âm sang katakana: タイン・フック寺 (タン・フック寺), バー・チュウ祠, ライ・タイン寺. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Tăng Phúc / Đền Bà Triệu / Chùa Lại Thành | Tăng Phúc 사찰 / Bà Triệu 사당 / Lại Thành 사찰 | `leftover_vietnamese` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với danh từ tiếng Hàn (사찰, 사당). | Phiên âm sang Hangul: 땅푹 사찰, 바찌에우 사당, 라이타인 사찰. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Chùa Tăng Phúc / Đền Bà Triệu / Chùa Lại Thành | Tăng Phúc寺 / Bà Triệu庙 / Lại Thành寺 | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với chữ Hán (寺, 庙). | Dịch sang Hán-Việt: 增福寺 / 赵夫人庙 / 赖城寺. |
