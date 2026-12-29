# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-bich-nam`

- **Route:** `/van-hoa/gia-lai/chua-bich-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-bich-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-bich-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-bich-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-bich-nam | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-bich-nam | 🟡 MEDIUM | 9 | 0 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-bich-nam | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-bich-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng Pagoda' \| Chuẩn H1='Thien Hung Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng寺' \| Chuẩn H1='ティエンフン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải寺' \| Chuẩn H1='ザック・ハイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Quang' \| Thực tế='Tịnh Quang寺' \| Chuẩn H1='ティンクアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Trên cổng chùa có dòng chữ “Duy tuệ thị nghiệp”, thể hiện quan niệm lấy trí tuệ làm nền tảng trên con đường tu học. Tinh | 사원 문에는 “유혜시업(唯慧是業)”이라는 글귀가 있는데, 이는 수행의 길에서 지혜를 근본으로 삼는다는 관념을 나타냅니다. 이러한 정신은 불자 공동체의 생활과 수행 공간으로서 사원의 역할과도 부합합니다. | `hanzi_in_ko` | Lẫn chữ Hán (唯慧是業) trong văn bản tiếng Hàn. | Chuyển chữ Hán (唯慧是業) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | ngôi chùa là một điểm dừng chân để tìm hiểu thêm về đời sống Phật giáo | 이 사원은 불교 생활과 지역의 문화 경관을 더 알아볼 수 있는 들러리입니다. | `mistranslation` | Dịch 'điểm dừng chân' thành '들러리' (nghĩa là phù dâu/người làm nền), làm sai lệch hoàn toàn nghĩa câu. | Thay '들러리입니다' bằng '들러볼 만한 곳입니다' hoặc '방문지입니다'. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng 사찰' \| Chuẩn H1='티엔흥 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải 사찰' \| Chuẩn H1='자각해 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Quang' \| Thực tế='Tịnh Quang 사찰' \| Chuẩn H1='뚜이프억 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng寺' \| Chuẩn H1='天兴寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Giác Hải | Giác Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải寺' \| Chuẩn H1='觉海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Tịnh Quang | Tịnh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Quang' \| Thực tế='Tịnh Quang寺' \| Chuẩn H1='净光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `de` | 🔵 LOW | `blocks[11]` | Các khóa tu niệm Phật từng được tổ chức tại đây | Hier wurden bereitsNianfo-Retreats unter der Anleitung von Hòa thượng Thích Nguyên Huệ abgehalten | `typo` | Thiếu khoảng trắng giữa 'bereits' và 'Nianfo-Retreats'. | Sửa 'bereitsNianfo-Retreats' thành 'bereits Nianfo-Retreats'. |
| `ja` | 🔵 LOW | `title` | Chùa Bích Nam - Gia Lai \| Deep Culture | ビックナム寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Bích Nam - Gia Lai \| Deep Culture | 빅남 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
