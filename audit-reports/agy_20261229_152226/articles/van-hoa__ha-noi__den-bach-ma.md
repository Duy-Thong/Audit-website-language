# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-bach-ma`

- **Route:** `/van-hoa/ha-noi/den-bach-ma`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-bach-ma
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-bach-ma.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-bach-ma | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-bach-ma | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `en` | 🟡 MEDIUM | `blocks[10]` | Nhà thờ Lớn Hà Nội | St. Joseph's Cathedral, Hanoi | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='St. Joseph's Cathedral, Hanoi' \| Chuẩn H1='Hanoi Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Pháp. | Place Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Hoàng thành Thăng Long | タンロン遺跡 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hoàng thành Thăng Long' \| Thực tế='タンロン遺跡' \| Chuẩn H1='タンロン皇城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺) thay vì phiên âm katakana nhất quán. | クアンスー寺 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[17]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) dù phía sau đã dịch là '広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Nhà thờ Lớn Hà Nội | 성 요셉 성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='성 요셉 성당' \| Chuẩn H1='하노이 대성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Đền Bạch Mã là một trong Thăng Long Tứ Trấn, giữ vai trò trấn giữ phía Đông kinh thành Thăng Long. Theo các thư tịch cổ, | 백마사는 탕롱 사진(昇龍四鎭) 중 하나로, 탕롱 왕도의 동쪽을 수호하는 역할을 담당했다. 고문헌에 따르면, 이 사당은 리태조 왕(1010년) 시대에 롱도(龍肚)를 모시기 위해 세워졌으며, 롱도는 탕롱 왕도의 성황신으 | `hanzi_in_ko` | Lẫn chữ Hán (四昇白肚鎭馬龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (四昇白肚鎭馬龍) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Trải qua nhiều thế kỷ, Đền Bạch Mã đã nhiều lần được trùng tu dưới các triều Lê và Nguyễn nhưng vẫn bảo tồn được bố cục | 수세기 동안 백마사는 레 왕조와 응우옌 왕조 시대에 여러 차례 중수되었으나, 의문(儀門), 방정(方亭), 전제(前祭), 대배(大拜), 후궁(後宮) 등 전통 건축 배치를 여전히 보존하고 있다. 이 유적에는 비석, 칙봉 | `hanzi_in_ko` | Lẫn chữ Hán (亭像儀前勅器大宮封後扁拜方柱神祭聯門額) trong văn bản tiếng Hàn. | Chuyển chữ Hán (亭像儀前勅器大宮封後扁拜方柱神祭聯門額) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Cùng với Đền Quán Thánh, Đền Voi Phục và Đền Kim Liên, Đền Bạch Mã hợp thành hệ thống Thăng Long Tứ Trấn – bốn ngôi đền | 꽌타인사, 보이푹사, 김리엔사와 함께 백마사는 탕롱 사진(昇龍四鎭) 체계를 이루고 있다. 이는 전통적 관념에 따라 탕롱 왕도의 사방을 수호하는 네 개의 신성한 사당이다. 2022년, 탕롱 사진(昇龍四鎭) 유적군은 총 | `hanzi_in_ko` | Lẫn chữ Hán (四昇鎭龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (四昇鎭龍) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hangul (사찰). | 꽌스 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Nhà thờ Lớn Hà Nội | 河内圣若瑟主教座堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lớn Hà Nội' \| Thực tế='河内圣若瑟主教座堂' \| Chuẩn H1='河内大教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[14]` | Chùa Quán Sứ | Quán Sứ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Sứ) với chữ Hán (寺). | 馆使寺 |
| `ko` | 🔵 LOW | `title` | Đền Bạch Mã - Hà Nội \| Deep Culture | 백마사 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
