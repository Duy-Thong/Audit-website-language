# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/tu-luong-xam`

- **Route:** `/van-hoa/hai-phong/tu-luong-xam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/tu-luong-xam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__tu-luong-xam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/tu-luong-xam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/tu-luong-xam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/tu-luong-xam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/tu-luong-xam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/tu-luong-xam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/tu-luong-xam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/tu-luong-xam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[10]` | Quần thể được bố trí theo lối “nội công, ngoại quốc”, với các hạng mục kiến trúc liên kết... | 建造物群は「内 công、外 quốc」の様式で配置され、建築項目が調和のとれた全体を形成しています。 | `mixed_script` | Mixed CJK characters and untranslated Vietnamese words ('内 công、外 quốc') instead of the Sino-Vietnamese architectural term '内工外国'. | 建造物群は「内工外国」の様式で配置され... |
| `es` | 🟡 MEDIUM | `blocks[10]` | Bước qua nghi môn, du khách có thể cảm nhận không gian kiến trúc trang nghiêm của Từ Lương Xâm. | Al cruzar el nghi môn, los visitantes pueden sentir el espacio arquitectónico solemne de Từ Lương Xâm. | `untranslated_term` | Common Vietnamese architectural term 'nghi môn' (ceremonial gate) is left untranslated in a Spanish sentence. | Al cruzar la puerta ceremonial (nghi môn), los visitantes... |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Bước qua nghi môn, du khách có thể cảm nhận không gian kiến trúc trang nghiêm của Từ Lương Xâm. Quần thể được bố trí the | 儀門をくぐると、訪問者はトゥ・ルオン・サムの厳粛な建築空間を感じることができます。建造物群は「内 công、外 quốc」の様式で配置され、建築項目が調和のとれた全体を形成しています。何度かの修復を経ても、建造物は伝統的な建築の痕跡を保持し | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (quốc」の様式で配置され、建築項目が調和のとれた全体を形成しています。何度かの修復を経ても、建造物は伝統的な建築の痕跡を保持し、ゴ・クエン王を祀る場所に特有の外観を創り出しています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Từ Lương Xâm tọa lạc tại phường Đông Hải, thành phố Hải Phòng. | 뜨르르엉쌈은 하이퐁시 동하이방에 위치해 있습니다. | `typo` | Corrupted Korean transliteration '뜨르르엉쌈' (extra '르' syllable) used in blocks[5,7,8,10,11,13,14], inconsistent with '뜨르엉쌈' in title/h1/headings. | 뜨르엉쌈은 하이퐁시 동하이방에 위치해 있습니다. |
| `ko` | 🔵 LOW | `title` | Từ Lương Xâm - Hải Phòng \| Deep Culture | 뜨르엉쌈 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
