# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/dinh-phuong-do`

- **Route:** `/van-hoa/thai-nguyen/dinh-phuong-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/dinh-phuong-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__dinh-phuong-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/dinh-phuong-do | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/dinh-phuong-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6]` | nhân vật lịch sử nổi tiếng dưới triều Lý... được giao giữ phủ Phú Lương và hai lần được nhà Lý gả công chúa. | 黎朝時代の著名な歴史的人物であるズオン・トゥ・ミン... フオン州の知府を任され、黎朝から二度にわたり皇女を娶った。 | `historical_and_toponym_error` | Dịch sai triều đại "triều Lý" / "nhà Lý" (thế kỷ XII) thành "黎朝" (triều Lê), và dịch sai "phủ Phú Lương" thành "フオン州". | Sửa "黎朝" thành "李朝" và "フオン州" thành "フールオン府". |
| `de` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `de` | 🟡 MEDIUM | `headings[5..7], blocks[22..24]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Đức. | Dịch sang tiếng Đức tương ứng cho cả 3 địa điểm. |
| `en` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối (Huong Ap Pagoda, 60 Fallen Youth Volunteers, Ong Pagoda, Museum, Tan Cuong Tea Hill) so với vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `en` | 🟡 MEDIUM | `headings[7], blocks[24]` | Đền Mục thờ Đức Vua Lý Nam Đế | Mục thờ Đức Vua Lý Nam Đế Temple | `partial_untranslated_nearby_place` | Cụm "thờ Đức Vua" vẫn còn nguyên tiếng Việt trong tên tiếng Anh. | Dịch thành "Mục Temple dedicated to King Lý Nam Đế". |
| `es` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `es` | 🟡 MEDIUM | `headings[5..7], blocks[22..24]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Tây Ban Nha. | Dịch sang tiếng Tây Ban Nha tương ứng cho cả 3 địa điểm. |
| `fr` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `fr` | 🟡 MEDIUM | `headings[5..7], blocks[22..24]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | `untranslated_nearby_place` | Ba tên địa điểm liên quan vẫn giữ nguyên tiếng Việt chưa dịch sang tiếng Pháp. | Dịch thành "Maison communale de Xuân La", "Pagode Hộ Lệnh", "Temple Mục dédié au roi Lý Nam Đế". |
| `ja` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (12 mục: thiếu headings[2], thừa 5 địa điểm), blocks (28 mục: gộp blocks[11..13], thừa 5 địa điểm) | `array_length_mismatch` | Gộp 3 block (blocks[11..13] bản vi) thành 1 block (blocks[11]), làm thiếu headings[2], đồng thời thừa 5 địa điểm gần đây ở cuối. | Tách lại đoạn đúng cấu trúc hoặc đồng bộ danh sách địa điểm gần đây về 3 mục như bản vi. |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[20..22]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Xuân La亭 \| Hộ Lệnh寺 \| Mục thờ Đức Vua Lý Nam Đế祠 | `mixed_script_nearby_place` | Trộn chữ Việt có dấu với chữ Hán Nhật; cụm "thờ Đức Vua" chưa dịch. | Dịch sang tiếng Nhật: "スアン・ラ亭", "ホ・レン寺", "リー・ナム・デー帝を祀るムック祠". |
| `ko` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `ko` | 🟡 MEDIUM | `headings[5..7], blocks[22..24]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Xuân La 정자 \| Hộ Lệnh 사찰 \| Mục thờ Đức Vua Lý Nam Đế 사당 | `mixed_script_nearby_place` | Trộn chữ Việt có dấu với tiếng Hàn; cụm "thờ Đức Vua" chưa dịch. | Dịch sang tiếng Hàn: "딘 쑤언 라", "호렌 사찰", "리남데 황제 모신 묵 사당". |
| `zh` | 🟡 MEDIUM | `headings, blocks` | headings (8 mục), blocks (25 mục) | headings (13 mục), blocks (30 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây về 3 mục như bản vi. |
| `zh` | 🟡 MEDIUM | `headings[5..7], blocks[22..24]` | Đình Xuân La \| Chùa Hộ Lệnh \| Đền Mục thờ Đức Vua Lý Nam Đế | Xuân La古亭 \| Hộ Lệnh寺 \| Mục thờ Đức Vua Lý Nam Đế庙 | `mixed_script_nearby_place` | Trộn chữ Việt có dấu với chữ Hán; cụm "thờ Đức Vua" chưa dịch. | Dịch sang tiếng Trung: "春罗亭", "护令寺", "供奉李南帝的穆祠". |
