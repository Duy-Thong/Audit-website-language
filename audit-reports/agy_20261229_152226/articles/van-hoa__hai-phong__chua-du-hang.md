# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-du-hang`

- **Route:** `/van-hoa/hai-phong/chua-du-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-du-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-du-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-du-hang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-du-hang | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-du-hang | 🟠 HIGH | 9 | 1 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-du-hang | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-du-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title,h1,headings[0],headings[2],blocks[5]` | Chùa Dư Hàng ... số 121 phố Dư Hàng | 즈하당 사원 ... 즈하당 거리 121번지 | `wrong_proper_name` | Tên riêng 'Dư Hàng' bị phiên âm sai thành '즈하당' (thêm âm '다') xuyên suốt bài thay vì '즈항'. | Đổi '즈하당' thành '즈항' (즈항 사원, 즈항 거리). |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải Pagoda' \| Chuẩn H1='Nam Hai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh Communal House' \| Chuẩn H1='Hang Kenh Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải寺' \| Chuẩn H1='南海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu寺' \| Chuẩn H1='普照寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh亭' \| Chuẩn H1='ハンケン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Điểm thu hút du khách thập phương là lối kiến trúc hình chữ Đinh, kết hợp nghệ thuật điêu khắc gỗ tinh xảo. Qua cổng Tam | 사방에서 찾아오는 방문객들을 끄는 점은 정(丁)자 모양의 건축 양식과 정교한 목조 조각 예술의 조화입니다. 삼관문을 지나면 5칸, 3층의 종루와 굽이치는 처마 끝을 가진 전통 건축의 흔적이 담긴 기와지붕 체계를 감상 | `hanzi_in_ko` | Lẫn chữ Hán (丁) trong văn bản tiếng Hàn. | Chuyển chữ Hán (丁) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | như khánh, chuông đồng lớn | 큰 동경, 동종과 함께 | `mistranslation` | 'khánh' (nhạc khí bằng đá/đồng) bị dịch nhầm thành '동경' (đồng kính = gương đồng). | Đổi '동경' thành '경쇠'. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải 사찰' \| Chuẩn H1='남하이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu 사찰' \| Chuẩn H1='포찌에우 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh 정자' \| Chuẩn H1='딘 항껜' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải寺' \| Chuẩn H1='南海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ, Chiếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Phổ Chiếu | Phổ Chiếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Chiếu' \| Thực tế='Phổ Chiếu寺' \| Chuẩn H1='普照寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh古亭' \| Chuẩn H1='行渠亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Dư Hàng - Hải Phòng \| Deep Culture | 즈하당 사원 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
