# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh`

- **Route:** `/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__mieu-ba-thien-hau-hoi-quan-tue-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `title, h1, blocks[5]` | Hội quán Tuệ Thành | Casa de Reuniones Hui Thanh | `proper_name` | Sai tên riêng 'Tuệ Thành' thành 'Hui Thanh' (không đúng cả âm Việt lẫn bính âm Trung Quốc). **→ Gợi ý:** Casa de Reuniones Tue Thanh |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Giác Lâm | Giác Lâm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ザックラム寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Pháp Hoa | Pháp Hoa寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). **→ Gợi ý:** ファップホア寺 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Giác Lâm | Giác Lâm 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 작럼 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Pháp Hoa | Pháp Hoa 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. **→ Gợi ý:** 팝호아 사찰 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Giác Lâm | Giác Lâm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 觉林寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Pháp Hoa | Pháp Hoa寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. **→ Gợi ý:** 法华寺 |
| `fr` | 🔵 LOW | `headings[10], blocks[17]` | Bảo tàng Thành phố Hồ Chí Minh | Musée de la Ville de Hô Chi Minh-Ville | `grammar_typo` | Lặp từ 'Ville' (de la Ville de Hô Chi Minh-Ville). **→ Gợi ý:** Musée de Hô Chi Minh-Ville |
