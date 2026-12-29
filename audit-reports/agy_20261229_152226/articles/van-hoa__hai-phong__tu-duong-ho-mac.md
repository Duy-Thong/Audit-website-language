# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/tu-duong-ho-mac`

- **Route:** `/van-hoa/hai-phong/tu-duong-ho-mac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/tu-duong-ho-mac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__tu-duong-ho-mac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[18]` | Chùa Nhân Trai | Nhân Trai Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai Pagoda' \| Chuẩn H1='Nhan Trai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[11]` | Di tích hiện còn lưu giữ sắc phong triều Khải Định cùng một số hiện vật thờ tự có giá trị... | El sitio aún conserva un edicto de la Dinastía Khai Dinh junto con algunos objetos de culto valiosos... | `historical_error` | Khải Định was an emperor/reign of the Nguyễn Dynasty, not a separate dynasty ('Dinastía Khai Dinh'). | ...un edicto imperial del reinado de Khải Định... |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh, Đình寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Đình' \| Thực tế='Vĩnh Đình寺' \| Chuẩn H1='ヴィン・ディン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai寺' \| Chuẩn H1='ニャンチャイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Từ đường họ Mạc được xây dựng theo kiến trúc truyền thống, mang phong cách nghệ thuật thời Nguyễn. Công trình có bố cục | 막씨 사당은 전통 건축으로 지어졌으며 응우옌 시대의 예술 양식을 지니고 있습니다. 건축물은 일(一)자형 배치로 3칸으로 이루어져 있으며, 철목 구조를 사용했습니다. 지붕은 비늘 기와로 이어져 있고, 문은 접이식 판자 | `hanzi_in_ko` | Lẫn chữ Hán (一) trong văn bản tiếng Hàn. | Chuyển chữ Hán (一) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Đình' \| Thực tế='Vĩnh Đình 사찰' \| Chuẩn H1='빈딘 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Nhân Trai | Nhân Trai 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai 사찰' \| Chuẩn H1='년짜이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh, Đình寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Đình' \| Thực tế='Vĩnh Đình寺' \| Chuẩn H1='永亭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Nhân Trai | Nhân Trai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai寺' \| Chuẩn H1='仁斋寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Khu tưởng niệm các Vua nhà Mạc | Khu tưởng niệm các Vua nhà Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Từ đường họ Mạc - Hải Phòng \| Deep Culture | 막씨 사당 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `title` | Từ đường họ Mạc - Hải Phòng \| Deep Culture | 莫朝祠堂 - 海防 \| Deep Culture | `mistranslation` | 'Từ đường họ Mạc' means the Mạc family/clan ancestral hall (莫氏祠堂), not the Mạc Dynasty hall (莫朝祠堂); the hall was built in 1905 for clan ancestors. | 莫氏祠堂 - 海防 \| Deep Culture |
