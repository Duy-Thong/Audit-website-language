# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-uoc-le`

- **Route:** `/van-hoa/ha-noi/lang-uoc-le`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-uoc-le
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-uoc-le.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-uoc-le | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-uoc-le | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-uoc-le | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-uoc-le | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-uoc-le | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[5]` | hệ thống đường làng, đình, chùa, nhà thờ họ | el sistema de caminos de la aldea, el đình, la pagoda, las casas de culto familiar | `untranslated_term` | Sót từ tiếng Việt 'đình' giữa câu tiếng Tây Ban Nha không giải thích. | el sistema de caminos de la aldea, la casa comunal (đình), la pagoda, las casas de culto familiar |
| `fr` | 🟡 MEDIUM | `description, blocks[4], blocks[6], blocks[7]` | nghề làm giò chả truyền thống | métier traditionnel de fabrication de pâté impérial et de saucisse | `cultural_mistranslation` | Trong tiếng Pháp 'pâté impérial' là nem rán/chả giò, không phải giò lụa (pâté vietnamien / mortadelle vietnamienne). | métier traditionnel de fabrication de pâté vietnamien (giò chả) |
| `de` | 🔵 LOW | `blocks[6]` | cư dân vùng châu thổ sông Hồng | Bewohner des Red-River-Deltas | `untranslated_term` | Để nguyên tên tiếng Anh 'Red-River-Deltas' trong văn bản tiếng Đức. | Bewohner des Deltas des Roten Flusses |
| `es` | 🔵 LOW | `blocks[6]` | cư dân vùng châu thổ sông Hồng | habitantes de la región del delta del río Hồng | `untranslated_term` | Để sót từ 'Hồng' trong 'río Hồng' thay vì dịch 'río Rojo'. | habitantes de la región del delta del río Rojo |
| `ko` | 🔵 LOW | `title` | Làng Ước Lễ - Hà Nội \| Deep Culture | 억레 마을 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
