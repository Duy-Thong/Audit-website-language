# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/dinh-xuan-la`

- **Route:** `/van-hoa/thai-nguyen/dinh-xuan-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/dinh-xuan-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__dinh-xuan-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/dinh-xuan-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/dinh-xuan-la | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/dinh-xuan-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/dinh-xuan-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/dinh-xuan-la | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6], blocks[9]` | toàn bộ kết cấu chính sử dụng gỗ lim... lưu giữ một cây lim cổ thụ | 主要構造全体にライムギリの木材が使用され... 古いライムギリの木が残されており | `mistranslation` | Dịch nhầm "gỗ lim / cây lim" (ironwood / Erythrophleum fordii) thành "ライムギリ" (cây đoạn/linden). | Sửa "ライムギリ" thành "鉄木（リム）" hoặc "リムの木". |
| `ja` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "スアン・ラ亭の伝統的な祭りは..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `ko` | 🟡 MEDIUM | `blocks[6], blocks[9]` | toàn bộ kết cấu chính sử dụng gỗ lim... lưu giữ một cây lim cổ thụ | 주요 구조 전체에 자단목(림)을 사용했습니다... 고목 자단나무(림)가 남아 있으며 | `mistranslation` | Dịch "gỗ lim" (ironwood) thành "자단목/자단나무" (gỗ tử đàn / rosewood). | Sửa "자단목(림)" thành "철목(림)" và "자단나무(림)" thành "철목(림나무)". |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Giá trị của Đình Xuân La còn được thể hiện qua hệ thống di vật được lưu giữ qua nhiều thế hệ. Các tư liệu của tỉnh ghi n | 딘 쑤언 라의 가치는 여러 세대에 걸쳐 보존된 유물 체계를 통해서도 드러납니다. 성 자료에 따르면, 정자에는 응우옌 왕조의 사액(勅封) 3점, 1883년에 마지막으로 필사된 한자-쯔놈으로 된 신보(神譜) Bản th | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: thần, sự | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "딘 쑤언 라 전통 축제는..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `zh` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "春罗亭传统庙会继续举办..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `zh` | 🔵 LOW | `blocks[14]` | thu hút người dân các xóm trong khu vực và du khách tham dự | 吸引了区域内各村干部群众和游客参加 | `extra_meaning` | Thêm từ "干部" (cán bộ) không có trong bản tiếng Việt. | Sửa "各村干部群众" thành "各村村民" hoặc "各村居民". |
