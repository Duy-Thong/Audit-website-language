# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/thap-binh-son`

- **Route:** `/van-hoa/phu-tho/thap-binh-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/thap-binh-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__thap-binh-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/thap-binh-son | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/thap-binh-son | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/thap-binh-son | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/thap-binh-son | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/thap-binh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/thap-binh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/thap-binh-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[24]` | Thiền viện Trúc Lâm Tây Thiên | 죽림 대이전 선원 | `proper_noun_mistranslation` | 'Tây Thiên' bị dịch sai thành '대이전' (âm Hán-Hàn sai, đúng phải là 떠이티엔 hoặc 서천). | 죽림 떠이티엔 선원 |
| `zh` | 🟠 HIGH | `description, blocks[4]` | tại xã Tam Sơn, tỉnh Phú Thọ | 富寿省三山县 | `mistranslation` | Đơn vị hành chính cấp 'xã' (社/乡) bị dịch nhầm thành '县' (huyện). | 富寿省三山社 |
| `en` | 🟡 MEDIUM | `headings[4], blocks[17]` | Làng cổ Hùng Lô | cổ Hùng Lô Village | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại trước tên riêng trong câu tiếng Anh. | Hung Lo Ancient Village |
| `en` | 🟡 MEDIUM | `headings[6], blocks[19]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân Temple | `untranslated_fragment` | Từ tiếng Việt 'thờ' bị sót lại trước tên riêng trong câu tiếng Anh. | Quoc To Lac Long Quan Temple |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[17]` | Làng cổ Hùng Lô | cổ Hùng Lô村 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('cổ Hùng Lô') ghép với chữ Hán '村'. | フンロー古村 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[19]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân祠 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('thờ Quốc Tổ Lạc Long Quân') ghép với chữ Hán '祠'. | 国祖ラック・ロン・クアン祠 |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[17]` | Làng cổ Hùng Lô | cổ Hùng Lô 마을 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('cổ Hùng Lô') ghép với tiếng Hàn '마을'. | 흥로 고대 마을 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[19]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân 사당 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('thờ Quốc Tổ Lạc Long Quân') ghép với tiếng Hàn '사당'. | 국조 락롱꾸언 사당 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[17]` | Làng cổ Hùng Lô | cổ Hùng Lô村 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('cổ Hùng Lô') ghép với chữ Hán '村'. | 雄炉古村 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[19]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân庙 | `mixed_script` | Sót chữ Latin có dấu tiếng Việt ('thờ Quốc Tổ Lạc Long Quân') ghép với chữ Hán '庙'. | 国祖貉龙君庙 |
