# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-ong-bac-bac-de-mieu`

- **Route:** `/van-hoa/an-giang/chua-ong-bac-bac-de-mieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-ong-bac-bac-de-mieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-ong-bac-bac-de-mieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟠 HIGH | 6 | 1 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 오우 북 사원 (북제묘) - 안장 \| Deep Culture | `mistranslated` | Phiên âm sai tên 'Ông Bắc' thành '오우 북'. | 옹박 사원 (북제묘) - 안장 \| Deep Culture |
| `zh` | 🟠 HIGH | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 北帝庙（关帝庙） - 安江 \| Deep Culture | `cultural_term_error` | Dịch sai Chùa Ông Bắc (Bắc Đế Miếu) thành '关帝庙' (Miếu Quan Công). | 翁北庙（北帝庙） - 安江 \| Deep Culture |
| `en` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tay An Ancient Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tây An Cổ Tự' \| Thực tế='Tay An Ancient Pagoda' \| Chuẩn H1='Tây An Ancient Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[6]` | Dấu ấn hội quán của cộng đồng người Hoa | L'empreinte de la maison de commerce de la communauté chinoise | `cultural_term_error` | Dịch 'hội quán' thành 'maison de commerce' (nhà buôn). | L'empreinte de la salle d'assemblée (hội quán) de la communauté chinoise |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Chùa Ông Bắc có diện tích khoảng 400 m², được xây dựng theo bố cục hình chữ “Quốc” (国), đặc trưng của kiến trúc hội quán | 오우 북 사원은 약 400m²의 면적으로, 화교 회관 건축의 특징인 '국(国)'자 형태의 배치로 지어졌습니다. 이 건축물은 기와지붕이 특징이며, 지붕 위에는 용, 봉황, 물고기, 코끼리, 팔선이 장식되어 있고, 광둥 | `hanzi_in_ko` | Lẫn chữ Hán (国) trong văn bản tiếng Hàn. | Chuyển chữ Hán (国) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Miếu Bà Chúa Xứ Núi Sam | Miếu Bà Chúa Xứ Núi Sam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Miếu, Xứ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | オンバック寺（北帝廟） - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 오우 북 사원 (북제묘) - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
