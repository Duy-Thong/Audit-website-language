# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-kim-quang`

- **Route:** `/van-hoa/ha-tinh/chua-kim-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-kim-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-kim-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-kim-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-kim-quang | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-kim-quang | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-kim-quang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-kim-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-kim-quang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-kim-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title, h1, headings[0], blocks` | Chùa Kim Quang (Kim Quang Tự) | 金光学寺（金光学寺） | `wrong_name` | Thêm thừa chữ Hán '学' (Học) vào tên chùa; 'Chùa Kim Quang' là '金光寺' chứ không phải '金光学寺'. | Sửa '金光学寺' thành '金光寺' trên toàn bộ bản tiếng Nhật. |
| `de` | 🟡 MEDIUM | `headings[2], blocks[4]` | ngôi cổ tự hơn 200 năm tuổi bên vùng biển Lộc Hà | ein über 200 Jahre alter alter Tempel an der Küste von Lộc Hà | `grammar_typo` | Lặp từ 'alter alter' trong cụm danh từ tiếng Đức. | Xóa một từ 'alter', sửa thành 'ein über 200 Jahre alter Tempel'. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Tổng bí thư Hà Huy Tập | Khu di tích Tổng bí thư Hà Huy Tập | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổng, thư, Tập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Quang | Thanh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang寺' \| Chuẩn H1='タインヴァン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感応寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Tổng bí thư Hà Huy Tập | Khu di tích Tổng bí thư Hà Huy Tập | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổng, thư, Tập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Quang | Thanh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang 사찰' \| Chuẩn H1='타인꽝 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn 사찰' \| Chuẩn H1='참선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[11], blocks[21]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | '사오' là từ vô nghĩa/lỗi đánh máy thay cho '사원' hoặc '사찰' (chùa). | Sửa thành '찌에우선 사찰' hoặc '조산사'. |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[22]` | Chùa Phổ Độ | 포득사 | `wrong_name` | Âm Hán-Hàn '포득' là Phổ Đức, không phải Phổ Độ ('포도'). | Sửa thành '포도사'. |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[10]` | Đại Hùng Bảo Điện từng giữ vị trí lớn nhất Hà Tĩnh | 하띤에서 가장 큰 대웅보전 | `omission` | Bỏ sót từ 'từng' (quá khứ/tại thời điểm đó), làm đổi nghĩa thành hiện tại vẫn lớn nhất. | Thêm '한때' hoặc '과거' (예: '한때 하띤에서 가장 컸던 대웅보전'). |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Tổng bí thư Hà Huy Tập | Khu di tích Tổng bí thư Hà Huy Tập | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổng, thư, Tập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Quang | Thanh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang寺' \| Chuẩn H1='清光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Cảm Sơn | Cảm Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn寺' \| Chuẩn H1='感山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Kim Quang - Hà Tĩnh \| Deep Culture | 김광사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
