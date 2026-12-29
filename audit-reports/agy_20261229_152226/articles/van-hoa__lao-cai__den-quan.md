# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-quan`

- **Route:** `/van-hoa/lao-cai/den-quan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-quan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-quan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-quan | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-quan | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-quan | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-quan | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-quan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-quan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-quan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[10]` | còn gọi Quan Đệ Nhị Thượng Ngàn | 別名関帝第二上Ngànを祀っています | `mixed_script` | Trộn chữ Hán và chữ Quốc ngữ có dấu ('上Ngàn') đồng thời dịch nhầm 'Quan' thành '関帝'. | Sửa thành 'クアン・デ・ニ・トゥオン・ガン（Quan Đệ Nhị Thượng Ngàn）'. |
| `ja` | 🟠 HIGH | `title` | Đền Quan - Lào Cai \| Deep Culture | 関帝廟 - ラオカイ省 \| Deep Culture | `wrong_cultural_term` | Đền Quan thờ Quan Đệ Nhị Giám sát trong tín ngưỡng Tứ phủ, không phải Quan Công (関帝廟). Lỗi lặp ở h1, description, headings[0,2,3], blocks[2,4,5,7,8,10,11]. | Sửa '関帝廟' thành 'クアン祠' hoặc '官祠', không dùng '関帝'. |
| `zh` | 🟠 HIGH | `title` | Đền Quan - Lào Cai \| Deep Culture | 关帝庙 - 老街 \| Deep Culture | `wrong_cultural_term` | Đền Quan thờ Quan Đệ Nhị Giám sát (Tứ phủ), không phải Quan Công/Quan Thánh Đế Quân (关帝庙). Lỗi lặp ở h1, description, headings[0,2,3], blocks[2,4,5,7,8,10,11]. | Sửa '关帝庙' thành '官祠' hoặc '关祠' (nhất quán với '二监关'). |
| `de` | 🟡 MEDIUM | `blocks[10]` | các lễ Thượng nguyên, vào hạ, ra hè và tất niên | die Zeremonien Thượng nguyên, vào hạ, ra hè und tất niên | `untranslated_word` | Sót các cụm từ tiếng Việt 'vào hạ', 'ra hè', 'tất niên' không dịch sang tiếng Đức. | Dịch nghĩa sang tiếng Đức (vd: 'Sommerbeginn-, Sommerende- und Jahresabschlusszeremonien'). |
| `de` | 🟡 MEDIUM | `blocks[5]` | được công nhận là Cây Di sản Việt Nam | der als Vietnamesisches Erbe-Baum anerkannt ist | `grammar_error` | Sai giống tính từ tiếng Đức: 'Baum' là giống đực (der Baum), phải dùng 'Vietnamesischer', không phải 'Vietnamesisches'. Lặp lại ở blocks[11]. | Sửa thành 'Vietnamesischer Erbe-Baum' (hoặc 'vietnamesischer Kulturerbe-Baum'). |
| `en` | 🟡 MEDIUM | `blocks[10]` | các lễ Thượng nguyên, vào hạ, ra hè và tất niên | holds Thượng nguyên, vào hạ, ra hè, and tất niên ceremonies | `untranslated_word` | Các từ tiếng Việt 'vào hạ', 'ra hè', 'tất niên' bị giữ nguyên không dịch hay giải thích. | Dịch nghĩa sang tiếng Anh (vd: 'entering-summer, ending-summer, and year-end ceremonies'). |
| `en` | 🟡 MEDIUM | `blocks[11]` | cây đa tía cao hơn 30m | a tía banyan tree over 30m tall | `untranslated_word` | Sót từ tiếng Việt 'tía' trong câu tiếng Anh. | Sửa 'tía' thành 'purple' hoặc 'red' ('a purple banyan tree'). |
| `es` | 🟡 MEDIUM | `blocks[10]` | các lễ Thượng nguyên, vào hạ, ra hè và tất niên | ceremonias de Thuong nguyen, vao ha, ra he y de fin de año | `untranslated_word` | Sót cụm từ tiếng Việt 'vao ha, ra he' giữa câu tiếng Tây Ban Nha. | Dịch nghĩa sang tiếng Tây Ban Nha (vd: 'inicio del verano, fin del verano'). |
| `fr` | 🟡 MEDIUM | `blocks[10]` | các lễ Thượng nguyên, vào hạ, ra hè và tất niên | les cérémonies de Thượng nguyên, vào hạ, ra hè et tất niên | `untranslated_word` | Sót các cụm từ tiếng Việt 'vào hạ', 'ra hè', 'tất niên' không dịch sang tiếng Pháp. | Dịch nghĩa sang tiếng Pháp (vd: 'entrée en été, sortie d'été et fin d'année'). |
| `en` | 🔵 LOW | `blocks[8]` | trùng tu theo kiến trúc chữ Đinh | restored with a chữ Đinh architectural layout | `untranslated_word` | Sót từ tiếng Việt 'chữ' trong câu tiếng Anh. | Sửa thành 'with a Đinh-shaped (T-shaped) architectural layout'. |
