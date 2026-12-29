# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/lang-uoc-le`

- **Route:** `/van-hoa/ha-noi/lang-uoc-le`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/lang-uoc-le
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__lang-uoc-le.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/lang-uoc-le | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/lang-uoc-le | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng lụa Vạn Phúc | lụa Vạn Phúc Village | `untranslated_term` | Sót từ tiếng Việt 'lụa' (viết thường) trong cụm tiếng Anh. **→ Gợi ý:** Van Phuc Silk Village |
| `en` | 🟡 MEDIUM | `headings[5], blocks[11]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ Village | `untranslated_term` | Sót từ tiếng Việt 'khảm trai' trong cụm tiếng Anh. **→ Gợi ý:** Chuyen My Mother-of-Pearl Inlay Village |
| `es` | 🟡 MEDIUM | `blocks[5]` | hệ thống đường làng, đình, chùa, nhà thờ họ | el sistema de caminos de la aldea, el đình, la pagoda, las casas de culto familiar | `untranslated_term` | Sót từ tiếng Việt 'đình' giữa câu tiếng Tây Ban Nha không giải thích. **→ Gợi ý:** el sistema de caminos de la aldea, la casa comunal (đình), la pagoda, las casas de culto familiar |
| `fr` | 🟡 MEDIUM | `description, blocks[4], blocks[6], blocks[7]` | nghề làm giò chả truyền thống | métier traditionnel de fabrication de pâté impérial et de saucisse | `cultural_mistranslation` | Trong tiếng Pháp 'pâté impérial' là nem rán/chả giò, không phải giò lụa (pâté vietnamien / mortadelle vietnamienne). **→ Gợi ý:** métier traditionnel de fabrication de pâté vietnamien (giò chả) |
| `ja` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `mixed_script` | Sót từ 'lụa' và trộn chữ Latin có dấu tiếng Việt với Kanji (村). **→ Gợi ý:** ヴァンフック絹村 |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[11]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ村 | `mixed_script` | Sót từ 'khảm trai' và trộn chữ Latin có dấu tiếng Việt với Kanji (村). **→ Gợi ý:** チュエンミー螺鈿細工村 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[12]` | Làng Cựu | Cựu村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Cựu) với Kanji (村). **→ Gợi ý:** クウ村 |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng lụa Vạn Phúc | lụa Vạn Phúc 마을 | `mixed_script` | Sót từ 'lụa' và trộn chữ Latin có dấu tiếng Việt với Hangul (마을). **→ Gợi ý:** 반푹 비단 마을 |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[11]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ 마을 | `mixed_script` | Sót từ 'khảm trai' và trộn chữ Latin có dấu tiếng Việt với Hangul (마을). **→ Gợi ý:** 쭈옌미 나전칠기 마을 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[12]` | Làng Cựu | Cựu 마을 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Cựu) với Hangul (마을). **→ Gợi ý:** 끄우 마을 |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[10]` | Làng lụa Vạn Phúc | lụa Vạn Phúc村 | `mixed_script` | Sót từ 'lụa' và trộn chữ Latin có dấu tiếng Việt với chữ Hán (村). **→ Gợi ý:** 万福丝绸村 |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[11]` | Làng khảm trai Chuyên Mỹ | khảm trai Chuyên Mỹ村 | `mixed_script` | Sót từ 'khảm trai' và trộn chữ Latin có dấu tiếng Việt với chữ Hán (村). **→ Gợi ý:** 专美螺钿村 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[12]` | Làng Cựu | Cựu村 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Cựu) với chữ Hán (村). **→ Gợi ý:** 旧村 |
| `de` | 🔵 LOW | `blocks[6]` | cư dân vùng châu thổ sông Hồng | Bewohner des Red-River-Deltas | `untranslated_term` | Để nguyên tên tiếng Anh 'Red-River-Deltas' trong văn bản tiếng Đức. **→ Gợi ý:** Bewohner des Deltas des Roten Flusses |
| `es` | 🔵 LOW | `blocks[6]` | cư dân vùng châu thổ sông Hồng | habitantes de la región del delta del río Hồng | `untranslated_term` | Để sót từ 'Hồng' trong 'río Hồng' thay vì dịch 'río Rojo'. **→ Gợi ý:** habitantes de la región del delta del río Rojo |
