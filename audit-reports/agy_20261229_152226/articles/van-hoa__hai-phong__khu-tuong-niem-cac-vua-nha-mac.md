# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac`

- **Route:** `/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__khu-tuong-niem-cac-vua-nha-mac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[5]` | thông qua không gian kiến trúc truyền thống, hệ thống thờ tự | durch traditionelle Architektur, das Kultursystem und die mit der Mạc-Dynastie verbundenen Spuren | `mistranslation` | 'hệ thống thờ tự' bị dịch nhầm thành 'Kultursystem' (hệ thống văn hóa) thay vì 'Kultsystem'. | durch traditionelle Architektur, das Kultsystem und die mit der Mạc-Dynastie verbundenen Spuren |
| `de` | 🟡 MEDIUM | `blocks[8]` | gồm nhiều hạng mục kiến trúc và không gian tưởng niệm | umfasst zahlreiche architektonische Kategorien und Gedenkräume | `mistranslation` | 'hạng mục kiến trúc' bị dịch sai thành 'architektonische Kategorien' (danh mục kiến trúc). | umfasst zahlreiche architektonische Bauwerke und Gedenkräume |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Nhân Trai | Nhân Trai Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nhân Trai' \| Thực tế='Nhân Trai Pagoda' \| Chuẩn H1='Nhan Trai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[10]` | Bước qua hệ thống nghi môn... gồm nghi môn, cầu đá, nhà văn bia, nhà giải vũ | Al cruzar el sistema de puertas nghi môn... como el nghi môn, puentes de piedra, la casa de estelas, la casa giải vũ | `untranslated_term` | Để sót từ tiếng Việt 'nghi môn', 'giải vũ' giữa câu tiếng Tây Ban Nha. | Al cruzar el sistema de puertas ceremoniales (nghi môn)... puentes de piedra, el pabellón de estelas, las galerías laterales |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[8..9]` | Chùa Nhân Trai / Chùa Vĩnh Đình | Nhân Trai寺 / Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺'. | ニャンチャイ寺 / ヴィン・ディン寺 |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[24]` | Chùa Hang | 쭈아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='쭈아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[8..9]` | Chùa Nhân Trai / Chùa Vĩnh Đình | Nhân Trai 사찰 / Vĩnh Đình 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul '사찰'. | 년짜이 사원 / 빈딘 사원 |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Từ đường họ Mạc | Từ đường họ Mạc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ, đường, họ, Mạc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[13]` | Chùa Hang | hang寺 | `mixed_script` | Để sót chữ Latin viết thường 'hang' ghép với chữ Hán '寺'. | 洞寺 |
| `zh` | 🟡 MEDIUM | `headings[8..9]` | Chùa Nhân Trai / Chùa Vĩnh Đình | Nhân Trai寺 / Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺'. | 仁斋寺 / 永亭寺 |
| `ko` | 🔵 LOW | `title` | Khu tưởng niệm các Vua nhà Mạc - Hải Phòng \| Deep Culture | 막 왕조 황제 추모 기념관 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
