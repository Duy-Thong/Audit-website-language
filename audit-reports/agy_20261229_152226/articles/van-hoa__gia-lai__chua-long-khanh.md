# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-long-khanh`

- **Route:** `/van-hoa/gia-lai/chua-long-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-long-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-long-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-long-khanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-long-khanh | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-long-khanh | 🟠 HIGH | 12 | 1 | 10 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-long-khanh | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-long-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-long-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-long-khanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | (Tham khảo) Cổ tự hơn 300 năm tuổi ngay trung tâm thành phố Quy Nhơn, chốn tâm linh bề thế. | （参考）クイニョン市中心部にある樹齢300年以上の古刹、壮大な聖地。 | `mistranslation` | Dùng "樹齢" (tuổi của cây) để chỉ tuổi của ngôi chùa ("Cổ tự hơn 300 năm tuổi"). | （参考）クイニョン市中心部にある300年以上の歴史を持つ古刹、壮大な聖地。 |
| `ko` | 🟠 HIGH | `blocks[13]` | vừa là một điểm dừng chân để tìm hiểu lịch sử Phật giáo địa phương. | 지역 불교 역사를 알아볼 수 있는 들러리 장소이기도 합니다. | `mistranslation` | Dịch nhầm "điểm dừng chân" (nơi ghé thăm) thành "들러리" (người làm nền / phù dâu, phù rể). | 지역 불교 역사를 알아볼 수 있는 방문지이기도 합니다. |
| `en` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ Pagoda' \| Chuẩn H1='Nguyen Hue Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh寺' \| Chuẩn H1='ミン・ティン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Ông Nhiêu | Ông Nhiêu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu寺' \| Chuẩn H1='オンニエウ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='グエン・フエ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Kiến trúc chữ “Khẩu” và tượng Phật A Di Đà 17 m | '구(口)'자 구조와 17m 아미타불상 | `hanzi_in_ko` | Lẫn chữ Hán (口) trong văn bản tiếng Hàn. | Chuyển chữ Hán (口) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Không gian Chùa Long Khánh được bố trí theo dạng chữ “Khẩu”, với các công trình sắp xếp bao quanh một khoảng không gian | 롱카인 사원의 공간은 '구(口)'자 형태로 배치되어 있으며, 건축물들이 중앙 공간을 둘러싸고 있습니다. 사원 건축은 전통적인 특징을 지니고 있으며, 암키와와 수키와로 된 기와지붕과 불교 예술의 흔적이 담긴 장식 세부 | `hanzi_in_ko` | Lẫn chữ Hán (口) trong văn bản tiếng Hàn. | Chuyển chữ Hán (口) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh 사찰' \| Chuẩn H1='민찐 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Ông Nhiêu | Ông Nhiêu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu 사찰' \| Chuẩn H1='오 니에우 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ 사찰' \| Chuẩn H1='응우옌후에 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại phường Quy Nhơn, tỉnh Gia Lai. | 자라이성 꾸이년坊에 위치해 있습니다. | `mixed_characters` | Trộn chữ Hán "坊" trực tiếp vào sau Hangul "꾸이년" thay vì viết bằng Hangul. | 자라이성 꾸이년 방에 위치해 있습니다. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Long Khánh, còn được biết đến với tên gọi Tổ đình Long Khánh, tọa lạc tại phường Quy Nhơn, tỉnh Gia Lai. Là một tro | 롱카인 사원은 롱카인 조정(祖庭)이라는 이름으로도 알려져 있으며, 자라이성 꾸이년坊에 위치해 있습니다. 꾸이년에서 가장 오래된 사원 중 하나로, 18세기 초부터 역사를 이어오며 여러 세대에 걸쳐 지역 불교 생활과 함 | `hanzi_in_ko` | Lẫn chữ Hán (坊庭祖) trong văn bản tiếng Hàn. | Chuyển chữ Hán (坊庭祖) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Trong số những hiện vật đáng chú ý có quả chuông Thái Bình Hồng Chung được đúc vào năm 1805 dưới triều Gia Long. Trên th | 주목할 만한 유물 중에는 자롱 황제 치세인 1805년에 주조된 타이빈홍쭝(太平洪鐘) 종이 있습니다. 종의 몸체에는 명문이 남아 있어 롱카인 사원의 역사와 관련된 자료 중 하나가 되었습니다. 사원은 또한 19세기 초의 | `hanzi_in_ko` | Lẫn chữ Hán (太寺平慶洪鐘龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (太寺平慶洪鐘龍) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Minh Tịnh | Minh Tịnh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh寺' \| Chuẩn H1='明净寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Ông Nhiêu | Ông Nhiêu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu寺' \| Chuẩn H1='翁饶寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='阮惠寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Long Khánh - Gia Lai \| Deep Culture | ロンカイン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Long Khánh - Gia Lai \| Deep Culture | 롱카인 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
