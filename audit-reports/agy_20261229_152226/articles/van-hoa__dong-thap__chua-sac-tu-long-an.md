# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-sac-tu-long-an`

- **Route:** `/van-hoa/dong-thap/chua-sac-tu-long-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-sac-tu-long-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-sac-tu-long-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-sac-tu-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-sac-tu-long-an | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-sac-tu-long-an | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-sac-tu-long-an | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-sac-tu-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-sac-tu-long-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-sac-tu-long-an | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thứu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu寺' \| Chuẩn H1='サク・トゥ・リン・トゥ寺院' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[8]` | cùng một cấp bằng sắc tứ | 勅額の位牌を下賜しました | `mistranslation` | Dịch sai `bằng sắc tứ` (văn bằng sắc phong của vua) thành `位牌` (bài vị thờ cúng). | Sửa thành `勅賜の辞令書` hoặc `勅賜の免状`. |
| `ja` | 🟡 MEDIUM | `description` | kiến trúc gỗ căm xe đồ sộ | 堂々たるカム xe 材の木造建築 | `mixed_script` | Trộn Katakana (カム), chữ Latin (xe) và Kanji (材) trong tên loại gỗ. | Sửa thành `カムセ材` hoặc `カム・セ材`. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sắc, Tứ, Thứu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu 사찰' \| Chuẩn H1='삭뜨린흐우 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sắc, Tứ, Thứu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu寺' \| Chuẩn H1='敕赐灵鹫寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Khu Di tích Chiến thắng Ấp Bắc | Ấp Bắc胜利遗址区 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấp, Bắc胜利遗址区) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Theo tư liệu lịch sử của chùa, đầu năm 1924, Hòa thượng Võ Ngộ Thông biết tin triều đình Huế tổ chức lễ mừng thọ vua Khả | 根据寺庙的历史资料，1924年初，和尚武悟通得知顺化朝廷为启定皇帝举办寿庆大典，便与侄子武公飞（Võ Công Phi）一同前往京城。同年八月十五日，二人经引荐在敕赐宝国寺觐见皇帝。会面中，和尚武悟通就南圻地区的情况进行了对答，并表达了心向 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (根据寺庙的历史资料，1924年初，和尚武悟通得知顺化朝廷为启定皇帝举办寿庆大典，便与侄子武公飞（Võ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `de` | 🔵 LOW | `blocks[10]` | các bao lam, liễn đối, hoành phi và đại tự | die Bao Lam, Liễn Đối, Hoành Phi und Đại Tự | `untranslated_term` | Giữ nguyên 4 danh từ tiếng Việt giữa câu tiếng Đức mà không dịch nghĩa. | Dịch nghĩa các thuật ngữ kiến trúc như `Schnitzbögen, Spruchpaare, Horizontaltafeln und Großzeichen`. |
| `es` | 🔵 LOW | `blocks[10]` | các bao lam, liễn đối, hoành phi và đại tự | los bao lam, los liễn đối, los hoành phi y los đại tự | `untranslated_term` | Giữ nguyên 4 danh từ tiếng Việt giữa câu tiếng Tây Ban Nha mà không dịch nghĩa. | Dịch nghĩa như `dinteles tallados, pareados, paneles horizontales y grandes caracteres`. |
| `ja` | 🔵 LOW | `title` | Chùa Sắc Tứ Long An - Đồng Tháp \| Deep Culture | サク・トゥ・ロンアン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Sắc Tứ Long An - Đồng Tháp \| Deep Culture | 사찰 삭뜨 롱안 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[5], blocks[8]` | bên rạch Tràm | 在檳（Tràm）河畔 / 檳河畔 | `mistranslation` | Dịch nhầm `Tràm` (cây tràm) thành chữ Hán `檳` (cây cau/binh lang). | Phiên âm hoặc dịch đúng nghĩa cây tràm (ví dụ `梣河` hoặc `茶姆河`). |
