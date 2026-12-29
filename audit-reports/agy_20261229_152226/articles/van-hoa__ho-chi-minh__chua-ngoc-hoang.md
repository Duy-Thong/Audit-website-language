# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-ngoc-hoang`

- **Route:** `/van-hoa/ho-chi-minh/chua-ngoc-hoang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-ngoc-hoang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-ngoc-hoang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟡 MEDIUM | 8 | 0 | 6 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-ngoc-hoang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Xá Lợi | Xá Lợi Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Xá Lợi' \| Thực tế='Xá Lợi Pagoda' \| Chuẩn H1='Xa Loi Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Dinh Độc Lập | 統一会堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='統一会堂' \| Chuẩn H1='独立宮殿' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Xá Lợi | Xá Lợi寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Xá Lợi) với chữ Hán (寺) trong tiếng Nhật; các bài khác dịch là シャー・ロイ寺. | シャー・ロイ寺 |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Dinh Độc Lập | 통일궁 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='통일궁' \| Chuẩn H1='독립궁' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Bảo tàng Chứng tích Chiến tranh | 전쟁 증적 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Chứng tích Chiến tranh' \| Thực tế='전쟁 증적 박물관' \| Chuẩn H1='전쟁 증거 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Ngọc Hoàng tọa lạc tại 73 Mai Thị Lựu, phường Tân Định, Thành phố Hồ Chí Minh, là công trình hơn 100 năm tuổi gắn v | 옥황사는 호치민시 떤딘구 마이티르우 73번지에 위치한 100년 이상 된 건축물로, 사이공 화교 공동체의 신앙 생활과 깊이 연결되어 있습니다. 도교 색채를 띤 사당에서 출발해 점차 불교와 민간 신앙이 어우러진 장소가 | `hanzi_in_ko` | Lẫn chữ Hán (子求) trong văn bản tiếng Hàn. | Chuyển chữ Hán (子求) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Ban đầu, công trình là điện thờ Ngọc Hoàng Thượng Đế do Lưu Minh, người Quảng Đông, xây dựng vào khoảng năm 1900. Đây là | 처음에는 광둥 출신 류민(劉明)이 1900년경 세운 옥황상제 사당이었습니다. 이곳은 옥황상제와 도교 신앙의 여러 신을 모시는 곳으로, 당시 사이공 화교 공동체의 정신생활을 반영했습니다. 1906년에 완성되었고 점차 | `hanzi_in_ko` | Lẫn chữ Hán (劉明) trong văn bản tiếng Hàn. | Chuyển chữ Hán (劉明) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Năm 1984, Hòa thượng Thích Vĩnh Khương đổi tên công trình thành Phước Hải Tự. Tuy nhiên, người dân vẫn quen gọi là Chùa | 1984년 틱빈크엉(Thích Vĩnh Khương) 스님이 사찰 이름을 프억하이사(Phước Hải Tự)로 바꾸었습니다. 그러나 사람들은 여전히 주신의 이름을 따라 옥황사라고 부르는 데 익숙합니다. 사찰 안에는 | `hanzi_in_ko` | Lẫn chữ Hán (母産神聖花金) trong văn bản tiếng Hàn. | Chuyển chữ Hán (母産神聖花金) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Năm 1984, Hòa thượng Thích Vĩnh Khương đổi tên công trình thành Phước Hải Tự. Tuy nhiên, người dân vẫn quen gọi là Chùa | 1984년 틱빈크엉(Thích Vĩnh Khương) 스님이 사찰 이름을 프억하이사(Phước Hải Tự)로 바꾸었습니다. 그러나 사람들은 여전히 주신의 이름을 따라 옥황사라고 부르는 데 익숙합니다. 사찰 안에는 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh, Khương, 프억하이사(Phước, Hải, Tự)로) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Dinh Độc Lập | 统一宫 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='统一宫' \| Chuẩn H1='独立宫' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Xá Lợi | Xá Lợi寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Xá Lợi) với chữ Hán (寺); các bài khác dịch là 舍利寺. | 舍利寺 |
| `ko` | 🔵 LOW | `headings[7], blocks[14]` | Chùa Xá Lợi | Xá Lợi 사찰 | `untranslated_fragment` | Sót tên tiếng Việt có dấu (Xá Lợi) trước danh từ tiếng Hàn (사찰); các bài khác dịch là 사리사. | 사리사 |
| `ko` | 🔵 LOW | `title` | Chùa Ngọc Hoàng - Hồ Chí Minh \| Deep Culture | 옥황사 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
