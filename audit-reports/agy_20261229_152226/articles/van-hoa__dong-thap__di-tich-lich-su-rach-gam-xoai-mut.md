# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut`

- **Route:** `/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__di-tich-lich-su-rach-gam-xoai-mut.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `description` | người anh hùng áo vải Nguyễn Huệ | the hero in cloth armor Nguyen Hue | `mistranslation` | Dịch `áo vải` (áo vải bình dân) thành `cloth armor` (áo giáp bằng vải), sai nghĩa lịch sử/văn hóa. | Sửa thành `the peasant-clad hero` hoặc `the plain-clothed hero`. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | 48 cột gỗ căm xe | 48本のカム xe 木材の柱 | `mixed_script` | Trộn Katakana (カム), chữ Latin (xe) và Kanji (木材), để sót chữ `xe` chưa phiên âm. | Sửa thành `48本のカムセ材の柱`. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sắc, Tứ, Thứu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu寺' \| Chuẩn H1='サク・トゥ・リン・トゥ寺院' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='リン・クアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | 48 cột gỗ căm xe | 48개의 검은 목재 기둥 | `mistranslation` | Dịch sai `gỗ căm xe` thành `검은 목재` (gỗ đen/gỗ mun), sai tên loại gỗ. | Sửa thành `48개의 깜쎄 목재 기둥`. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sắc, Tứ, Thứu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu 사찰' \| Chuẩn H1='삭뜨린흐우 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang 사찰' \| Chuẩn H1='린광 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sắc, Tứ, Thứu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Sắc Tứ Linh Thứu | Sắc Tứ Linh Thứu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Sắc Tứ Linh Thứu' \| Thực tế='Sắc Tứ Linh Thứu寺' \| Chuẩn H1='敕赐灵鹫寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='灵光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Khu Di tích Chiến thắng Ấp Bắc | Ấp Bắc胜利遗址区 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấp, Bắc胜利遗址区) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `es` | 🔵 LOW | `blocks[11]` | mái lợp ngói âm dương | techo de tejas âm dương | `untranslated_term` | Để sót từ tiếng Việt `âm dương` chưa dịch trong tiếng Tây Ban Nha. | Sửa thành `techo de tejas yin-yang`. |
| `ja` | 🔵 LOW | `title` | Di tích lịch sử Rạch Gầm - Xoài Mút - Đồng Tháp \| Deep Culture | ラックガム・ソアイムット歴史遺跡 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Di tích lịch sử Rạch Gầm - Xoài Mút - Đồng Tháp \| Deep Culture | 라익감-쏘아이묵 역사 유적지 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
