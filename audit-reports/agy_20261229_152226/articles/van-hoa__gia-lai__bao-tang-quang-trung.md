# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/bao-tang-quang-trung`

- **Route:** `/van-hoa/gia-lai/bao-tang-quang-trung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/bao-tang-quang-trung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__bao-tang-quang-trung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/bao-tang-quang-trung | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/bao-tang-quang-trung | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/bao-tang-quang-trung | 🟠 HIGH | 9 | 2 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/bao-tang-quang-trung | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/bao-tang-quang-trung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm Quy Nhơn khoảng 45–50km | 꾸이년 중심지에서 약 4550km 떨어져 있습니다. | `number_error` | Mất dấu gạch nối trong khoảng cách '45–50km', biến thành '4550km' (sai số liệu nghiêm trọng). | Sửa '4550km' thành '45~50km'. |
| `ko` | 🟠 HIGH | `headings[11]` | Chùa Tịnh Quang | 뚜이프억 사원 | `wrong_entity_name` | Dịch nhầm tên 'Chùa Tịnh Quang' thành '뚜이프억 사원' (Chùa Tuy Phước); lỗi lặp lại ở blocks[19]. | Sửa '뚜이프억 사원' thành '띤꽝 사원'. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vân Sơn' \| Thực tế='Vân Sơn Pagoda' \| Chuẩn H1='Van Son Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thập Tháp' \| Thực tế='Thập Tháp Pagoda' \| Chuẩn H1='Thap Thap Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Mai' \| Thực tế='Hương Mai寺' \| Chuẩn H1='フオンマイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vân Sơn' \| Thực tế='Vân Sơn寺' \| Chuẩn H1='ヴァンソン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thập Tháp' \| Thực tế='Thập Tháp寺' \| Chuẩn H1='トゥパップ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Mai' \| Thực tế='Hương Mai 사찰' \| Chuẩn H1='후옹마이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vân Sơn' \| Thực tế='Vân Sơn 사찰' \| Chuẩn H1='반선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thập Tháp' \| Thực tế='Thập Tháp 사찰' \| Chuẩn H1='탑사 (십탑사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Mai | Hương Mai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Mai' \| Thực tế='Hương Mai寺' \| Chuẩn H1='香梅寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Vân Sơn | Vân Sơn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vân Sơn' \| Thực tế='Vân Sơn寺' \| Chuẩn H1='云山寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thập) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thập Tháp | Thập Tháp寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thập Tháp' \| Thực tế='Thập Tháp寺' \| Chuẩn H1='十塔寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `de` | 🔵 LOW | `blocks[7]` | Được xếp hạng di tích quốc gia đặc biệt vào năm 2014 | Seit 2014 als nationales Sondendenkmal eingestuft | `typo` | Lỗi chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r', đúng là 'Sonderdenkmal'). | Sửa 'Sondendenkmal' thành 'Sonderdenkmal'. |
| `ja` | 🔵 LOW | `title` | Bảo tàng Quang Trung - Gia Lai \| Deep Culture | クアン・チュン博物館 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Quang Trung - Gia Lai \| Deep Culture | 꽝쭝 박물관 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
