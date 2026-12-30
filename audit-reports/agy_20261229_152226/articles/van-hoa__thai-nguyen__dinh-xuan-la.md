# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/dinh-xuan-la`

- **Route:** `/van-hoa/thai-nguyen/dinh-xuan-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/dinh-xuan-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__dinh-xuan-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/dinh-xuan-la | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/dinh-xuan-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6], blocks[9]` | toàn bộ kết cấu chính sử dụng gỗ lim... lưu giữ một cây lim cổ thụ | 主要構造全体にライムギリの木材が使用され... 古いライムギリの木が残されており | `mistranslation` | Dịch nhầm "gỗ lim / cây lim" (ironwood / Erythrophleum fordii) thành "ライムギリ" (cây đoạn/linden). | Sửa "ライムギリ" thành "鉄木（リム）" hoặc "リムの木". |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[20..22]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Đức. | Dịch sang tiếng Đức tương ứng cho cả 3 địa điểm. |
| `en` | 🟡 MEDIUM | `headings[6], blocks[22]` | Đền Mục thờ Đức Vua Lý Nam Đế | Mục thờ Đức Vua Lý Nam Đế Temple | `partial_untranslated_nearby_place` | Cụm "thờ Đức Vua" vẫn còn nguyên tiếng Việt trong tên tiếng Anh. | Dịch thành "Mục Temple dedicated to King Lý Nam Đế". |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[20..22]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Tây Ban Nha. | Dịch sang tiếng Tây Ban Nha tương ứng cho cả 3 địa điểm. |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[20..22]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Pháp. | Dịch thành "Maison communale de Phương Độ", "Pagode Hộ Lệnh", "Temple Mục dédié au roi Lý Nam Đế". |
| `ja` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "スアン・ラ亭の伝統的な祭りは..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `ja` | 🟡 MEDIUM | `headings[5..7], blocks[20..22]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Phương Độ亭 \| Hộ Lệnh寺 \| Mục thờ Đức Vua Lý Nam Đế祠 | `mixed_script_nearby_place` | Trộn chữ Việt có dấu với chữ Hán Nhật; cụm "thờ Đức Vua" chưa dịch. | Dịch sang tiếng Nhật: "フオン・ドー亭", "ホ・レン寺", "リー・ナム・デー帝を祀るムック祠". |
| `ko` | 🟡 MEDIUM | `blocks[6], blocks[9]` | toàn bộ kết cấu chính sử dụng gỗ lim... lưu giữ một cây lim cổ thụ | 주요 구조 전체에 자단목(림)을 사용했습니다... 고목 자단나무(림)가 남아 있으며 | `mistranslation` | Dịch "gỗ lim" (ironwood) thành "자단목/자단나무" (gỗ tử đàn / rosewood). | Sửa "자단목(림)" thành "철목(림)" và "자단나무(림)" thành "철목(림나무)". |
| `ko` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "딘 쑤언 라 전통 축제는..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `ko` | 🟡 MEDIUM | `headings[5..7], blocks[20..22]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Phương Độ 정자 \| Hộ Lệnh 사찰 \| Mục thờ Đức Vua Lý Nam Đế 사당 | `mixed_script_nearby_place` | Trộn chữ Việt có dấu với tiếng Hàn; cụm "thờ Đức Vua" chưa dịch. | Dịch sang tiếng Hàn: "딘 프엉도", "호렌 사찰", "리남데 황제 모신 묵 사당". |
| `zh` | 🟡 MEDIUM | `headings` | headings (12 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2]) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "春罗亭传统庙会继续举办..." (trùng với blocks[14]). | Xóa headings[2] để mảng headings khớp 12 mục như bản vi. |
| `zh` | 🟡 MEDIUM | `headings[5..7], headings[12], blocks[20..22], blocks[27]` | Đình Phương Độ \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế \| Chùa Hang | Phương Độ古亭 \| Hộ Lệnh寺 \| Mục thờ Đức Vua Lý Nam Đế庙 \| hang寺 | `mixed_script_nearby_place` | Trộn chữ Việt với chữ Hán; "hang寺" viết chữ Latin thường "hang" ghép với "寺". | Dịch sang tiếng Trung: "芳度亭", "护令寺", "供奉李南帝的穆祠", "杭寺". |
| `zh` | 🔵 LOW | `blocks[14]` | thu hút người dân các xóm trong khu vực và du khách tham dự | 吸引了区域内各村干部群众和游客参加 | `extra_meaning` | Thêm từ "干部" (cán bộ) không có trong bản tiếng Việt. | Sửa "各村干部群众" thành "各村村民" hoặc "各村居民". |
