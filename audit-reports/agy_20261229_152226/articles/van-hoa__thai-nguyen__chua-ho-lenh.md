# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/chua-ho-lenh`

- **Route:** `/van-hoa/thai-nguyen/chua-ho-lenh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/chua-ho-lenh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__chua-ho-lenh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-ho-lenh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/chua-ho-lenh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[10], blocks[20]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Vietnam Museum of Ethnology | `wrong_entity_name` | Dịch nhầm tên Bảo tàng Văn hóa các Dân tộc Việt Nam thành tên của Bảo tàng Dân tộc học Việt Nam ở Hà Nội. | Museum of Cultures of Vietnam's Ethnic Groups |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Đức. | Gemeinschaftshaus Phương Độ; Gemeinschaftshaus Xuân La; Pagode Hương Ấp - Vạn Xuân Tự |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Tây Ban Nha. | Casa comunal de Phương Độ; Casa comunal de Xuân La; Pagoda Hương Ấp - Vạn Xuân Tự |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Pháp. | Maison communale de Phương Độ; Maison communale de Xuân La; Pagode Hương Ấp - Vạn Xuân Tự |
| `ja` | 🟡 MEDIUM | `description, blocks[4]` | Chùa Hộ Lệnh, tên chữ là Linh Quang Tự | ホ・レン寺は、字名をリン・クアン・トゥ・トゥといい | `typo` | Lặp âm 'トゥ' ('リン・クアン・トゥ・トゥ' thay vì 'リン・クアン・トゥ'). | リン・クアン・トゥ（Linh Quang Tự） |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Phương Độ亭; Xuân La亭; Hương Ấp - Vạn Xuân Tự寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '亭', '寺' ở 3 địa điểm liên quan. | フオン・ドー亭; スアン・ラ亭; フオン・アップ寺（万春寺） |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Phương Độ 정자; Xuân La 정자; Hương Ấp - Vạn Xuân Tự 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hangul ở 3 địa điểm liên quan. | 프엉도 정자; 쑤언라 정자; 흐엉업 사찰 - 반쑤언 사 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[18]` | Đội 91 Bắc Thái | 박북(北太) 91부대 | `proper_name_error` | Phiên âm sai địa danh 'Bắc Thái' thành '박북' (Bắc Bắc) dù chú thích Hán tự là 北太. | 박타이(北太) 91부대 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[14..16]` | Đình Phương Độ; Đình Xuân La; Chùa Hương Ấp - Vạn Xuân Tự | Phương Độ古亭; Xuân La古亭; Hương Ấp - Vạn Xuân Tự寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán ở 3 địa điểm liên quan. | 芳度古亭; 春罗古亭; 香邑寺 - 万春寺 |
