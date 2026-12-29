# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu`

- **Route:** `/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-ong-nui-linh-phong-thien-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟠 HIGH | 11 | 1 | 9 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[7]` | Mộc Y Sơn Ông, nghĩa là “ông núi mặc áo vỏ cây” | 목의산옹(木醫山翁), 즉 '나무껍질 옷을 입은 산의 노인' | `wrong_hanja` | Sai chữ Hán cho "Mộc Y" (áo vỏ cây): dùng "醫" (y = thầy thuốc) thay vì "衣" (y = áo). | 목의산옹(木衣山翁), 즉 '나무껍질 옷을 입은 산의 노인' |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Linh Sơn Pagoda' \| Chuẩn H1='Linh Son Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Linh Sơn寺' \| Chuẩn H1='リンソン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa寺' \| Chuẩn H1='フオックサ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Linh Sơn 사찰' \| Chuẩn H1='린선 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa 사찰' \| Chuẩn H1='프억사 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tên chữ Linh Phong Thiền Tự | 한자로 린프엉티엔뜨(靈風禪寺)라 하며 | `wrong_hanja` | Sai chữ Hán cho "Linh Phong": dùng "風" (phong = gió) thay vì "峰" (phong = đỉnh núi). | 한자로 린프엉티엔뜨(靈峰禪寺)라 하며 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Ông Núi, tên chữ Linh Phong Thiền Tự, nằm trên đỉnh Chóp Vung thuộc dãy núi Bà, nay thuộc thôn Phương Phi, xã Cát T | 오응누이 사원은 한자로 린프엉티엔뜨(靈風禪寺)라 하며, 바산맥에 속한 쩝붕 정상에 위치해 있으며, 현재는 자라이성 깟띠엔사 프엉피 마을에 속한다. 이 사원은 산 중턱, 산림 공간 사이에 자리 잡고 있으며, 넓게는 평 | `hanzi_in_ko` | Lẫn chữ Hán (寺禪靈風) trong văn bản tiếng Hàn. | Chuyển chữ Hán (寺禪靈風) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Lịch sử chùa gắn với thiền sư Lê Ban, thường được gọi là Tánh Ban. Năm 1702, ông tìm đến vùng núi Bà để tu hành, trước t | 사원의 역사는 흔히 딴반이라 불리는 선사 레반과 연결되어 있다. 1702년, 그는 수행을 위해 바산 지역을 찾았고, 처음에는 현재 조사굴(항또)로 알려진 석굴에서 은둔 수행을 했다. 그 후 산비탈에 작은 암자를 세우 | `hanzi_in_ko` | Lẫn chữ Hán (勇寺山木泉翁醫) trong văn bản tiếng Hàn. | Chuyển chữ Hán (勇寺山木泉翁醫) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Đến năm 1733, chúa Nguyễn Phúc Chú cảm phục đạo hạnh của nhà sư, ban cho ông pháp hiệu Tịnh Giác Thiện Trì Đại Lão Thiền | 1733년, 응우옌 푹 쭈 왕은 스님의 도행에 감복하여 그에게 법호 딘지악 티엔찌 다이 라오 티엔스(淨覺善持大老禪師)를 내리고, 중뚜옌뜨를 기와를 얹은 더 큰 사원으로 재건하여 린프엉티엔뜨라는 이름을 붙이게 했다. | `hanzi_in_ko` | Lẫn chữ Hán (善大師持淨禪老覺) trong văn bản tiếng Hàn. | Chuyển chữ Hán (善大師持淨禪老覺) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Linh Sơn | Linh Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Linh Sơn寺' \| Chuẩn H1='灵山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Phước Sa | Phước Sa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa寺' \| Chuẩn H1='福沙寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Culture | オンヌイ寺（霊峰禅寺） - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Culture | 오응누이 사원 (린프엉티엔뜨) - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
