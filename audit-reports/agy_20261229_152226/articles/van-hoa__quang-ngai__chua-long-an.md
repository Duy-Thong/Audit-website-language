# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-long-an`

- **Route:** `/van-hoa/quang-ngai/chua-long-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-long-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-long-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-long-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-long-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-long-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phước Lộc / Chùa Bảo Linh | Phước Lộc寺 / Bảo Linh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Kanji '寺' ở phần Địa điểm gần đây. | フォックロック寺 / バオリン寺 |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phước Lộc / Chùa Bảo Linh | Phước Lộc 사찰 / Bảo Linh 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Hangul '사찰' ở phần Địa điểm gần đây. | 프억록 사원 / 바오린 사원 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[9]` | Đại Hùng Điện với mái cong và sắc đỏ nâu đặc trưng | 大雄宝殿，具有 characteristic 的翘角屋顶与红褐色调 | `untranslated_word_in_sentence` | Sót từ tiếng Anh 'characteristic' chưa dịch giữa câu tiếng Trung. | 大雄宝殿，具有特色的翘角屋顶与红褐色调 |
| `zh` | 🟡 MEDIUM | `headings[7..8], blocks[15..16]` | Chùa Phước Lộc / Chùa Bảo Linh | Phước Lộc寺 / Bảo Linh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' ở phần Địa điểm gần đây. | 福禄寺 / 宝灵寺 |
