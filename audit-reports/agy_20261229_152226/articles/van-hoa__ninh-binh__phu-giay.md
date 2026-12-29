# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/phu-giay`

- **Route:** `/van-hoa/ninh-binh/phu-giay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/phu-giay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__phu-giay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/phu-giay | 🟠 HIGH | 4 | 2 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/phu-giay | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[4]` | thống nhất tên gọi “Phủ Dầy” thay cho “Phủ Giầy” | 「フーザイ廟」の名称を「フーザイ廟」に代わるものとして正式に統一しました | `mistranslation` | Cả 'Phủ Dầy' và 'Phủ Giầy' đều dịch thành 'フーザイ廟', làm câu mất nghĩa phân biệt tên gọi. | 「Phủ Giầy」に代えて「Phủ Dầy（フーザイ廟）」の名称を正式に統一しました |
| `ja` | 🟠 HIGH | `blocks[7]` | các dãy giải vũ | 解雨の列 | `mistranslation` | 'giải vũ' (dãy hành lang hai bên sân đền) bị dịch sai chữ Hán thành '解雨' (giải mưa). | 回廊（解武）の列 |
| `de` | 🟡 MEDIUM | `blocks[8]` | thủy đình 3 gian bằng gỗ lim | ein dreiräumiges Wasserpavillon aus Eisenholz | `grammar_error` | Danh từ 'Pavillon' giống đực (der Pavillon), dùng 'dreiräumiges' sai giống ngữ pháp tiếng Đức. | ein dreiräumiger Wasserpavillon aus Eisenholz |
| `de` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | `untranslated_term` | Tên các địa điểm gần đây chưa được dịch sang tiếng Đức. | Pagode Phúc Chỉ / Pagode Đệ Tứ / Historische Stätte Trần-Tempel |
| `en` | 🟡 MEDIUM | `blocks[7]` | Nội trùng thềm, ngoại chữ quốc; phương đình; giải vũ; lầu Cô, lầu Cậu | outer quốc character; phương đình pavilions; rows of giải vũ along with lầu Cô, lầu Cậu | `untranslated_term` | Nhiều thuật ngữ kiến trúc truyền thống Việt Nam để nguyên tiếng Việt không chú thích. | outer 'quốc' (国) character; square pavilions (phương đình); side corridors (giải vũ); Cô and Cậu pavilions |
| `en` | 🟡 MEDIUM | `blocks[8]` | chồng diêm ba tầng, năm gác lâu | three-tiered chồng diêm style, five gác lâu | `untranslated_term` | Thuật ngữ kiến trúc 'chồng diêm', 'gác lâu' để nguyên tiếng Việt không giải nghĩa. | three-tiered overlapping-roof (chồng diêm) style, five upper pavilions (gác lâu) |
| `en` | 🟡 MEDIUM | `headings[6], blocks[16]` | Khu di tích Đền Trần | Khu di tích Đền Trần | `untranslated_term` | Tên địa điểm gần đây chưa được dịch sang tiếng Anh. | Tran Temple Relic Site |
| `es` | 🟡 MEDIUM | `blocks[7], blocks[8]` | ngoại chữ quốc | exterior en forma de 国 | `mixed_script` | Trộn ký tự chữ Hán '国' trực tiếp vào câu tiếng Tây Ban Nha. | exterior en forma del carácter 'quốc' (国) |
| `es` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | `untranslated_term` | Tên các địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Phúc Chỉ / Pagoda Đệ Tứ / Sitio histórico del Templo Trần |
| `fr` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | `untranslated_term` | Tên các địa điểm gần đây chưa được dịch sang tiếng Pháp. | Pagode Phúc Chỉ / Pagode Đệ Tứ / Site historique du temple Trần |
| `ja` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Phúc Chỉ寺 / Đệ Tứ寺 / Khu di tích Đền Trần | `mixed_script_untranslated` | Trộn chữ Latin có dấu với chữ Hán ('寺') và để nguyên 'Khu di tích Đền Trần' chưa dịch. | フックチー寺 / デートゥ寺 / チャン廟遺跡群 |
| `ko` | 🟡 MEDIUM | `blocks[8]` | bằng gỗ lim | 자단나무로 된 | `mistranslation` | 'gỗ lim' (ironwood/철목) bị dịch nhầm thành '자단나무' (gỗ tử đàn/trắc). | 철목(림목)으로 된 |
| `ko` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Phúc Chỉ 사찰 / Đệ Tứ 사찰 / Khu di tích Đền Trần | `mixed_script_untranslated` | Trộn chữ Latin có dấu với Hangul và để nguyên 'Khu di tích Đền Trần' chưa dịch. | 푹찌 사찰 / 데뜨 사찰 / 쩐 사당 유적지 |
| `zh` | 🟡 MEDIUM | `blocks[8]` | bằng gỗ lim | 红木建造的 | `mistranslation` | 'gỗ lim' (铁木/格木) bị dịch nhầm thành '红木' (gỗ hồng mộc). | 铁木建造的 |
| `zh` | 🟡 MEDIUM | `headings[4], headings[5], headings[6]` | Chùa Phúc Chỉ / Chùa Đệ Tứ / Khu di tích Đền Trần | Phúc Chỉ寺 / Đệ Tứ寺 / Khu di tích Đền Trần | `mixed_script_untranslated` | Trộn chữ Latin có dấu với chữ Hán và để nguyên 'Khu di tích Đền Trần' chưa dịch. | 福址寺 / 第四寺 / 陈祠遗迹区 |
| `de` | 🔵 LOW | `blocks[4], blocks[11]` | Phủ Dầy hiện thuộc... / ...tín ngưỡng thờ Mẫu. | „Phu Day gehört heute... / ...weiterzugeben.“ | `formatting_error` | Cặp ngoặc „ “ thừa bao quanh toàn bộ 8 đoạn thân bài. | Bỏ dấu „ ở đầu blocks[4] và dấu “ ở cuối blocks[11] |
| `en` | 🔵 LOW | `blocks[11]` | kéo hoa trượng | kéo hoa trượng | `untranslated_term` | Tên trò chơi dân gian để nguyên tiếng Việt không giải nghĩa. | flower-staff pulling (kéo hoa trượng) |
| `fr` | 🔵 LOW | `blocks[4], blocks[11]` | Phủ Dầy hiện thuộc... / ...tín ngưỡng thờ Mẫu. | « Le Phu Day se trouve... / ...culte des Mères. » | `formatting_error` | Cặp ngoặc « » thừa bao quanh toàn bộ 8 đoạn thân bài. | Bỏ dấu « ở đầu blocks[4] và dấu » ở cuối blocks[11] |
| `ja` | 🔵 LOW | `blocks[4], blocks[11]` | Phủ Dầy hiện thuộc... / ...tín ngưỡng thờ Mẫu. | 「フーザイ廟は現在... / ...重要な空間です。」 | `formatting_error` | Cặp ngoặc kép 「」 thừa bao quanh toàn bộ 8 đoạn thân bài. | Bỏ dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[11] |
