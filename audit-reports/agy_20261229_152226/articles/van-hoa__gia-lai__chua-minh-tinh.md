# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-minh-tinh`

- **Route:** `/van-hoa/gia-lai/chua-minh-tinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-minh-tinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-minh-tinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-minh-tinh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-minh-tinh | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-minh-tinh | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-minh-tinh | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-minh-tinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-minh-tinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-minh-tinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | tọa lạc tại số 35 đường Hàm Nghi, phường Quy Nhơn Nam, tỉnh Gia Lai. | 잘라이성 꾸이년남방 껌응이 거리 35번지에 자리 잡고 있습니다. | `wrong_place_name` | Tên đường "Hàm Nghi" bị phiên âm sai thành "껌응이" (trong khi description và blocks[8] viết đúng là "함응이"). | 잘라이성 꾸이년남 방 함응이 거리 35번지에 자리 잡고 있습니다. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ Pagoda' \| Chuẩn H1='Nguyen Hue Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Long Khánh | Long Khánh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh寺' \| Chuẩn H1='ロンカイン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Ông Nhiêu | Ông Nhiêu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu寺' \| Chuẩn H1='オンニエウ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='グエン・フエ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Minh Tịnh được xây dựng theo bố cục hình chữ “Khẩu”, gồm chánh điện, nhà tổ và hai dãy đông đường, tây đường. Các c | 민찐 사원은 ‘구(口)’자 형태의 배치로 지어졌으며, 대웅전, 조사당, 동랑과 서랑 두 채로 구성되어 있습니다. 건축물들은 같은 공간 안에 서로 연결되도록 배치되어 있어, 이 지역의 여러 다른 사원들과 비교해도 상당 | `hanzi_in_ko` | Lẫn chữ Hán (口) trong văn bản tiếng Hàn. | Chuyển chữ Hán (口) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Long Khánh | Long Khánh 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh 사찰' \| Chuẩn H1='롱카인 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Ông Nhiêu | Ông Nhiêu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu 사찰' \| Chuẩn H1='오 니에우 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ 사찰' \| Chuẩn H1='응우옌후에 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Long Khánh | Long Khánh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh寺' \| Chuẩn H1='隆庆寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Ông Nhiêu | Ông Nhiêu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Nhiêu' \| Thực tế='Ông Nhiêu寺' \| Chuẩn H1='翁饶寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='阮惠寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Minh Tịnh - Gia Lai \| Deep Culture | ミン・ティン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Minh Tịnh - Gia Lai \| Deep Culture | 민찐 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
