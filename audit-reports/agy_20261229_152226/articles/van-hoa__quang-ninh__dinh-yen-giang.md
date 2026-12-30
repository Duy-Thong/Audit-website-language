# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/dinh-yen-giang`

- **Route:** `/van-hoa/quang-ninh/dinh-yen-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/dinh-yen-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__dinh-yen-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/dinh-yen-giang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/dinh-yen-giang | 🔵 LOW | 2 | 0 | 0 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description, blocks[5], blocks[7], blocks[9..11], headings[4]` | Đình Yên Giang | Die Yên Giang-Gemeinschaftshaus | `grammar_gender_error` | Danh từ 'Gemeinschaftshaus' trong tiếng Đức là giống trung (das Haus), dùng mạo từ 'Die' (hoặc 'der' ở headings[4]) là sai ngữ pháp. | Das Yên Giang-Gemeinschaftshaus / des Yên Giang-Gemeinschaftshauses |
| `en` | 🟡 MEDIUM | `headings[9], blocks[16]` | Miếu Tiên Công | Miếu Tiên Công | `untranslated_nearby_place` | Tên địa điểm liên quan ở cuối bài không được dịch sang tiếng Anh, giữ nguyên tiếng Việt có dấu. | Tien Cong Shrine |
| `fr` | 🟡 MEDIUM | `description, blocks[5], blocks[7], blocks[10], blocks[11]` | Đình Yên Giang | Le Maison communale Yên Giang | `grammar_gender_error` | Danh từ 'maison' trong tiếng Pháp là giống cái (féminin), dùng mạo từ 'Le' là sai ngữ pháp. | La Maison communale Yên Giang |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Đống Phúc | Đống Phúc寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với Hán tự trong mục Địa điểm gần đây. | ドンフック寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Miếu Tiên Công | Miếu Tiên Công | `untranslated_nearby_place` | Tên địa điểm liên quan không được dịch sang tiếng Nhật. | 仙公廟 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Đống Phúc | Đống Phúc 사찰 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn trong mục Địa điểm gần đây. | 동푹 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Miếu Tiên Công | Miếu Tiên Công | `untranslated_nearby_place` | Tên địa điểm liên quan không được dịch sang tiếng Hàn. | 미에우 티엔 꽁 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Đống Phúc | Đống Phúc寺 | `mixed_script_nearby_place` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán trong mục Địa điểm gần đây. | 同福寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Miếu Tiên Công | Miếu Tiên Công | `untranslated_nearby_place` | Tên địa điểm liên quan không được dịch sang tiếng Trung. | 仙公庙 |
| `de` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Miếu) trong Địa điểm gần đây chưa được dịch sang tiếng Đức. | Đống Phúc-Pagode / Chanh-Pagode / Tempel Tiên Công |
| `es` | 🔵 LOW | `blocks[5]` | tọa lạc tại phường Quảng Yên, tỉnh Quảng Ninh | se encuentra en Phường Quảng Yên, provincia de Quảng Ninh | `leftover_vietnamese_word` | Sót từ tiếng Việt 'Phường' chưa dịch sang tiếng Tây Ban Nha. | se encuentra en el barrio Quảng Yên, provincia de Quảng Ninh |
| `es` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Miếu) trong Địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Đống Phúc / Pagoda Chanh / Templo Tiên Công |
| `fr` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | Chùa Đống Phúc / Chùa Chanh / Miếu Tiên Công | `untranslated_nearby_place` | Các danh từ loại hình di tích (Chùa, Miếu) trong Địa điểm gần đây chưa được dịch sang tiếng Pháp. | Pagode Đống Phúc / Pagode Chanh / Temple Tiên Công |
