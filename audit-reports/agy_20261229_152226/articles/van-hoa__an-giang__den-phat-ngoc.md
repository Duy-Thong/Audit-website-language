# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/den-phat-ngoc`

- **Route:** `/van-hoa/an-giang/den-phat-ngoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/den-phat-ngoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__den-phat-ngoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/den-phat-ngoc | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[10]` | Tây An Cổ Tự | 西山古寺 | `mistranslated` | Dịch sai địa danh: Tây An Cổ Tự bị dịch nhầm thành 西山古寺 (Tây Sơn). | 西安古寺 |
| `de` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Vĩnh Tế, tỉnh An Giang | in der Vinh-Te-Ward, Provinz An Giang | `unnatural_phrasing` | Để nguyên từ tiếng Anh 'Ward' chưa dịch trong câu tiếng Đức. | im Stadtbezirk Vĩnh Tế, Provinz An Giang |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc (Bac De Mieu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc (Bac De Mieu) Pagoda' \| Chuẩn H1='Chua Ong Bac (Bac De Mieu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc寺' \| Chuẩn H1='オンバック寺（北帝廟）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc 사찰' \| Chuẩn H1='오우 북 사원 (북제묘)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Vĩnh Tế, tỉnh An Giang | 안장성 빈테坊에 속한 | `unnatural_phrasing` | Lẫn ký tự Hán tự '坊' trong văn bản tiếng Hàn. | 안장성 빈테방(프엉)에 속한 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Bắc (Bắc Đế Miếu)' \| Thực tế='Ông Bắc寺' \| Chuẩn H1='北帝庙（关帝庙）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Đền Phật Ngọc - An Giang \| Deep Culture | 玉仏寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đền Phật Ngọc - An Giang \| Deep Culture | 옥불사 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
