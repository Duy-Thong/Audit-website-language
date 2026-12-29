# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-vinh-dinh`

- **Route:** `/van-hoa/hai-phong/chua-vinh-dinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-vinh-dinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-vinh-dinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-vinh-dinh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-vinh-dinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-vinh-dinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[12]` | những pho tượng Phật và tượng thờ như A Di Đà, Hộ Pháp, Đức Ông | Buddha statues and worship statues such as Amitabha, Dharma Protectors, and the Earth God | `mistranslation` | Dịch sai "Đức Ông" (vị thánh bảo hộ chùa/Cấp Cô Độc) thành "Earth God" (Thổ Địa). **→ Gợi ý:** Amitabha, Dharma Protectors, and Duc Ong (Anathapindika) |
| `de` | 🟡 MEDIUM | `blocks[10]` | gồm 5 gian tiền đường và 3 gian Phật điện. | und umfasst 5 Joche der Tiền Đường und 3 Joche des Phật Điện. | `untranslated_term` | Để sót từ tiếng Việt "Tiền Đường", "Phật Điện" trong câu tiếng Đức (lặp lại ở blocks[12]). **→ Gợi ý:** und umfasst 5 Joche der Vorhalle und 3 Joche der Buddha-Halle. |
| `fr` | 🟡 MEDIUM | `blocks[10]` | gồm 5 gian tiền đường và 3 gian Phật điện. | comprenant 5 travées de tiền đường et 3 travées de Phật điện. | `untranslated_term` | Để sót từ tiếng Việt "tiền đường", "Phật điện" trong câu tiếng Pháp (lặp lại ở blocks[12]). **→ Gợi ý:** comprenant 5 travées de salle antérieure et 3 travées de sanctuaire de Bouddha. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với chữ Hán (寺). **→ Gợi ý:** ニャンチャイ寺 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với Hangul (사찰). **→ Gợi ý:** 년짜이 사원 |
| `zh` | 🟡 MEDIUM | `headings[14], blocks[24]` | Chùa Hang | hang寺 | `mixed_script` | Trộn chữ Latin viết thường (hang) với chữ Hán (寺). **→ Gợi ý:** 洞寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Nhân Trai) với chữ Hán (寺). **→ Gợi ý:** 仁斋寺 |
