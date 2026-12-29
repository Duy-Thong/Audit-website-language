# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-ba-danh`

- **Route:** `/van-hoa/ninh-binh/chua-ba-danh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-ba-danh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-ba-danh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-ba-danh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-ba-danh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-ba-danh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-ba-danh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-ba-danh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-ba-danh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-ba-danh | 🟠 HIGH | 3 | 1 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings` | Đền Trần Thương, Làng lụa Nha Xá, Đền Lảnh Giang, Hồ Bán Nguyệt, Đền Mẫu | (Missing headings[7..11] and blocks[17..21]; ends after 'Chùa Long Đọi Sơn') | `omission_array_mismatch` | headings has 7 items instead of 12 and blocks has 17 items instead of 22: the last 5 nearby places are missing. | Add the translated 5 nearby places to headings[7..11] and blocks[17..21]. |
| `es` | 🟡 MEDIUM | `blocks[7]` | Tam quan, khu thờ tự, dải vũ, nhà khách, nhà tăng... | Tam quan, área de culto, dải vũ, casa de huéspedes, casa de monjes... | `untranslated_word_in_sentence` | Vietnamese architectural term 'dải vũ' (corridors/galleries) is left untranslated in the Spanish sentence. | Translate 'dải vũ' as 'galerías' or 'corredores'. |
| `es` | 🟡 MEDIUM | `blocks[8]` | ...góp phần hình thành một không gian tĩnh tại, phù hợp với chức năng tín ngưỡng... | ...contribuyen a formar un espacio estático, adecuado a la función religiosa... | `mistranslation` | 'tĩnh tại' (tranquil, serene, peaceful) is mistranslated as 'estático' (static, motionless). | Replace 'espacio estático' with 'espacio sereno' or 'espacio apacible'. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | ...với tổng số gần ""40 gian"". | ...総数は約「40棟」です。 | `mistranslation_cultural_term` | 'gian' in traditional Vietnamese pagoda architecture means 'bays/compartments' (間/区画), not '40 separate buildings' (40棟). | Translate '40 gian' as '約40間' or '約40の区画'. |
| `ja` | 🟡 MEDIUM | `headings[5..6]` | Chùa Bầu, Chùa Long Đọi Sơn | Bầu寺, Long Đọi Sơn寺 | `mixed_script` | Mixed Vietnamese Latin script with diacritics and Japanese kanji ('Bầu寺', 'Long Đọi Sơn寺') instead of katakana transliteration. | Transliterate consistently into katakana: 'バウ寺', 'ロンドイソン寺'. |
| `ko` | 🟡 MEDIUM | `headings[5..6]` | Chùa Bầu, Chùa Long Đọi Sơn | Bầu 사찰, Long Đọi Sơn 사찰 | `mixed_script` | Mixed Vietnamese Latin script with diacritics and Hangul ('Bầu 사찰', 'Long Đọi Sơn 사찰') in headings and blocks[15..16]. | Transliterate into Hangul: '버우 사찰', '롱도이선 사찰'. |
| `zh` | 🟡 MEDIUM | `headings[5..6]` | Chùa Bầu, Chùa Long Đọi Sơn | Bầu寺, Long Đọi Sơn寺 | `mixed_script` | Mixed Vietnamese Latin script with diacritics and Chinese characters ('Bầu寺', 'Long Đọi Sơn寺') in headings and blocks[15..16]. | Use Sino-Vietnamese/Chinese characters: '宝寺' (or '泡寺'), '龙队山寺'. |
| `fr` | 🔵 LOW | `blocks[4]` | Chùa Bà Đanh, tên chữ ""Bảo Sơn Tự""... | « La pagode Bà Đanh, de son nom sino-vietnamien "Bảo Sơn Tự"... | `punctuation_artifact` | Stray unmatched opening guillemet '«' at the beginning of the paragraph. | Remove the leading '« '. |
| `ja` | 🔵 LOW | `blocks[4]` | Chùa Bà Đanh, tên chữ ""Bảo Sơn Tự"" , hiện thuộc phường Kim Bảng... | 「バダイン寺は、字名を『バオソン寺』といい... | `punctuation_artifact` | Stray unmatched opening Japanese quotation mark '「' at the start of the paragraph. | Remove the leading '「'. |
