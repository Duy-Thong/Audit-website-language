# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-linh-son`

- **Route:** `/van-hoa/gia-lai/chua-linh-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-linh-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-linh-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-linh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-linh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Ông Núi (Linh Phong Thiền Tự) | Ông Núi (Linh Phong Thien Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Núi (Linh Phong Thiền Tự)' \| Thực tế='Ông Núi (Linh Phong Thien Tu) Pagoda' \| Chuẩn H1='Ong Nui Pagoda (Linh Phong Zen Pagoda)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[2]` | Chùa Linh Sơn | Linh Sơn Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Linh Sơn Pagoda' \| Chuẩn H1='Linh Son Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[2]` | Chùa Linh Sơn | Pagoda Linh Sơn | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Sơn' \| Thực tế='Pagoda Linh Sơn' \| Chuẩn H1='Pagoda Linh Son' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[5]` | cộng đồng cư dân từ miền Trung | la communauté de habitants venus du Centre | `grammar_error` | Thiếu tỉnh lược nguyên âm "d'" hoặc mạo từ "des" trước "habitants" (âm h câm): "de habitants" sai ngữ pháp tiếng Pháp. | la communauté d'habitants venus du Centre |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Ông Núi (Linh Phong Thiền Tự) | Ông Núi寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Núi (Linh Phong Thiền Tự)' \| Thực tế='Ông Núi寺' \| Chuẩn H1='オンヌイ寺（霊峰禅寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa寺' \| Chuẩn H1='フオックサ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Ông Núi (Linh Phong Thiền Tự) | Ông Núi 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Núi (Linh Phong Thiền Tự)' \| Thực tế='Ông Núi 사찰' \| Chuẩn H1='오응누이 사원 (린프엉티엔뜨)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa 사찰' \| Chuẩn H1='프억사 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Ông Núi (Linh Phong Thiền Tự) | Ông Núi寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông Núi (Linh Phong Thiền Tự)' \| Thực tế='Ông Núi寺' \| Chuẩn H1='翁山寺（灵峰禅寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Phước Sa | Phước Sa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phước Sa' \| Thực tế='Phước Sa寺' \| Chuẩn H1='福沙寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Tịnh Xá Ngọc Hòa | Tịnh Xá Ngọc Hòa | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Linh Sơn - Gia Lai \| Deep Culture | リンソン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Sơn - Gia Lai \| Deep Culture | 린선 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
