# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-hien-nam`

- **Route:** `/van-hoa/gia-lai/chua-hien-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-hien-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-hien-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-hien-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-hien-nam | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-hien-nam | 🟡 MEDIUM | 9 | 0 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-hien-nam | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-hien-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-hien-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-hien-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Lòng Sông | Lòng Sông Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông Cathedral' \| Chuẩn H1='Lòng Sông Church' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | với sự phối hợp giữa nhà chùa và nghệ nhân Trần Quốc Ẩn | 寺と芸人チャン・クオック・アンの協力によって製作され | `mistranslation` | Dịch 'nghệ nhân' thành '芸人' (nghĩa là nghệ sĩ hài/người làm trò giải trí), sai nghĩa so với nghệ nhân thủ công. | Thay '芸人' bằng '職人' hoặc '工芸家'. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Phước' \| Thực tế='Long Phước寺' \| Chuẩn H1='ロンフオック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Lòng Sông | Lòng Sông大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông大聖堂' \| Chuẩn H1='ロンソン教会' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Những chiếc đèn lồng được chế tác với sự phối hợp giữa nhà chùa và nghệ nhân Trần Quốc Ẩn, tạo nên không gian trang trí | 등불은 사원과 장인 쩐꾸옥언(陳國隱)의 협력으로 제작되어 부처님 오신 날을 위한 장식 공간을 만들었습니다. 이 이정표는 대규모 장식 활동을 기록했을 뿐만 아니라 히엔남 사원의 100년 이상 역사에서 중요한 점이 되었 | `hanzi_in_ko` | Lẫn chữ Hán (國陳隱) trong văn bản tiếng Hàn. | Chuyển chữ Hán (國陳隱) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Phước' \| Thực tế='Long Phước 사찰' \| Chuẩn H1='롱프억 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Lòng Sông | Lòng Sông 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông 대성당' \| Chuẩn H1='롱송 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Hiển Nam nằm tại phường Quy Nhơn Nam, tỉnh Gia Lai. Được khai sơn vào năm 1919, ngôi chùa đã trải qua hơn một thế k | 히엔남 사원은 자라이성 꾸이년남 방에 위치해 있습니다. 1919년에 창건된 이 사원은 꾸이년 지역의 많은 변화와 함께 한 세기 이상을 존재해 왔습니다. 민수대도(明師大道) 계열의 시설에서 시작하여 히엔남 사원은 점차 | `hanzi_in_ko` | Lẫn chữ Hán (大師明道) trong văn bản tiếng Hàn. | Chuyển chữ Hán (大師明道) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Hiển Nam được Lão sư Đặng Vận Hoằng, đạo hiệu Kỳ Phương, thuộc dòng phái Minh Sư Đại Đạo khai sơn vào năm 1919 trên | 히엔남 사원은 민수대도 계열의 노사(老師) 당반호앙(鄧運弘), 도호 기프엉(奇芳)에 의해 1919년 불자가 헌납한 땅에 창건되었습니다. 한 세기 이상 동안 이 사원은 여러 세대에 의해 보존되고 이어져 왔습니다. | `hanzi_in_ko` | Lẫn chữ Hán (奇師弘老芳運鄧) trong văn bản tiếng Hàn. | Chuyển chữ Hán (奇師弘老芳運鄧) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Qua các thế hệ trụ trì, trong đó có Đại sư Thích Chơn Tôn và Thượng tọa Thích Quảng Châu, Chùa Hiển Nam từng bước được g | 대사 틱쩐톤(釋眞尊)과 상좌 틱꽝쩌우(釋廣洲)를 포함한 여러 세대의 주지를 거치면서 히엔남 사원은 점차 보존되고 발전되어 이 지역에서 오랜 역사를 가진 사원 중 하나가 되었습니다. | `hanzi_in_ko` | Lẫn chữ Hán (尊廣洲眞釋) trong văn bản tiếng Hàn. | Chuyển chữ Hán (尊廣洲眞釋) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Long Phước | Long Phước寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Phước' \| Thực tế='Long Phước寺' \| Chuẩn H1='隆福寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Nhà thờ Lòng Sông | Lòng Sông大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông大教堂' \| Chuẩn H1='泷江教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Hiển Nam - Gia Lai \| Deep Culture | ヒエンナム寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Hiển Nam - Gia Lai \| Deep Culture | 히엔남 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
