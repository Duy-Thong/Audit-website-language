# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de`

- **Route:** `/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__den-muc-tho-duc-vua-ly-nam-de.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Hương Ấp - Vạn Xuân Tự寺 | `mixed_language` | Trộn tiếng Việt có dấu với chữ Hán/Nhật '寺' ở mục địa điểm gần đây (lặp lại ở blocks[14], tương tự headings[5] 'Phương Độ亭', headings[6] 'Xuân La亭'). | フオンアップ寺（万春寺） |
| `ko` | 🟠 HIGH | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Hương Ấp - Vạn Xuân Tự 사찰 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Hàn '사찰' ở mục địa điểm gần đây (lặp lại ở blocks[14], tương tự headings[5] 'Phương Độ 정자', headings[6] 'Xuân La 정자'). | 흐엉업 사찰 - 반쑤언사 |
| `zh` | 🟠 HIGH | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Hương Ấp - Vạn Xuân Tự寺 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Trung '寺' ở mục địa điểm gần đây (lặp lại ở blocks[14], tương tự headings[5] 'Phương Độ古亭', headings[6] 'Xuân La古亭'). | 香邑寺（万春寺） |
| `de` | 🟡 MEDIUM | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Đức (lặp lại ở blocks[14], tương tự headings[5] 'Đình Phương Độ', headings[6] 'Đình Xuân La'). | Pagode Hương Ấp - Vạn Xuân Tự |
| `en` | 🟡 MEDIUM | `headings[9]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | National Historical Relic Site of 60 Fallen Youth Volunteers of Company 915, North Thai Unit 91. | `wrong_place_name` | Dịch sai địa danh 'Bắc Thái' (tỉnh Bắc Thái cũ) thành 'North Thai' (lặp lại ở blocks[19]). | National Historical Relic Site of 60 Fallen Youth Volunteers of Company 915, Unit 91 of Bắc Thái. |
| `es` | 🟡 MEDIUM | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha (lặp lại ở blocks[14], tương tự headings[5] 'Đình Phương Độ', headings[6] 'Đình Xuân La'). | Pagoda Hương Ấp - Vạn Xuân Tự |
| `fr` | 🟡 MEDIUM | `headings[4]` | Chùa Hương Ấp - Vạn Xuân Tự | Chùa Hương Ấp - Vạn Xuân Tự | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Pháp (lặp lại ở blocks[14], tương tự headings[5] 'Đình Phương Độ', headings[6] 'Đình Xuân La'). | Pagode Hương Ấp - Vạn Xuân Tự |
| `ko` | 🟡 MEDIUM | `headings[9]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | 제915대대 박북(北太) 91부대 청년돌격대 60명 열사 국가역사유적지 | `wrong_place_name` | Dịch sai tên tỉnh cũ 'Bắc Thái' thành '박북(北太)' (lặp lại ở blocks[19]). | 제915중대 박타이(北太) 91부대 청년돌격대 60열사 국가역사유적지 |
