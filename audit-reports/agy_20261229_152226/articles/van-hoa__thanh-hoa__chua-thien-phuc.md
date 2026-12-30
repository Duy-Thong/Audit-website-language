# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-thien-phuc`

- **Route:** `/van-hoa/thanh-hoa/chua-thien-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-thien-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-thien-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-thien-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-thien-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-thien-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-thien-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-thien-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-thien-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-thien-phuc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `description` | Ngôi chùa Phật giáo tĩnh mịch làng quê | (Référence) Un pagode bouddhique paisible de la campagne | `grammar_error` | Sai giống ngữ pháp tiếng Pháp: 'pagode' là danh từ giống cái (une pagode), dùng sai mạo từ 'Un pagode'. | Sửa 'Un pagode bouddhique paisible' thành 'Une pagode bouddhique paisible'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đền Cô Tiên / Chùa Đại Bi / Chùa Thanh Hà | Cô Tiên祠 / Đại Bi寺 / Thanh Hà寺 | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với hậu tố chữ Hán (祠, 寺). | Phiên âm sang katakana: コーティエン祠 / ダイビー寺 / タインハー寺. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đền Cô Tiên / Chùa Đại Bi / Chùa Thanh Hà | Cô Tiên 사당 / Đại Bi 사찰 / Thanh Hà 사찰 | `leftover_vietnamese` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với danh từ tiếng Hàn (사당, 사찰). | Phiên âm sang Hangul: 꼬띠엔 사당 / 다이비 사찰 / 타인하 사찰. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đền Cô Tiên / Chùa Đại Bi / Chùa Thanh Hà | Cô Tiên庙 / Đại Bi寺 / Thanh Hà寺 | `mixed_script_untranslated` | Tên địa danh lân cận còn sót tiếng Việt có dấu ghép với chữ Hán (庙, 寺). | Dịch sang Hán-Việt: 姑仙庙 / 大悲寺 / 清河寺. |
