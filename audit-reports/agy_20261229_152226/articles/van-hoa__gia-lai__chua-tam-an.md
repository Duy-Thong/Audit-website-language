# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-tam-an`

- **Route:** `/van-hoa/gia-lai/chua-tam-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-tam-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-tam-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-tam-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-tam-an | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-tam-an | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-tam-an | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-tam-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-tam-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-tam-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ Pagoda' \| Chuẩn H1='Nguyen Hue Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[8], blocks[16]` | Tháp đôi | đôi Tower | `leftover_vietnamese` | Từ tiếng Việt 'đôi' bị sót lại dạng viết thường khi dịch 'Tháp đôi' sang tiếng Anh. | Sửa thành 'Tháp Đôi (Twin Towers)' hoặc 'Twin Towers'. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='グエン・フエ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Tháp đôi | đôi塔 | `leftover_vietnamese` | Từ tiếng Việt 'đôi' bị sót lại khi dịch 'Tháp đôi' sang tiếng Nhật. | Sửa thành 'タップドイ（双塔）' hoặc '双塔'. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ 사찰' \| Chuẩn H1='응우옌후에 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Tháp đôi | đôi 탑 | `leftover_vietnamese` | Từ tiếng Việt 'đôi' bị sót lại khi dịch 'Tháp đôi' sang tiếng Hàn. | Sửa thành '탑도이(쌍탑)' hoặc '쌍탑'. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tổ Đình Sơn Long | Tổ Đình Sơn Long | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, Đình, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='阮惠寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Tháp đôi | đôi塔 | `leftover_vietnamese` | Từ tiếng Việt 'đôi' bị sót lại khi dịch 'Tháp đôi' sang tiếng Trung. | Sửa thành '双塔' hoặc '婆罗门双塔'. |
| `de` | 🔵 LOW | `blocks[9]` | vận động xây dựng Cô Ký Nhi viện trong giai đoạn 1961–1962 | ihr Einsatz für den Bau des Cô Ký Nhi viện in den Jahren 1961–1962 | `leftover_vietnamese` | Từ tiếng Việt 'viện' bị sót lại chưa dịch trong cụm 'Cô Ký Nhi viện'. | Sửa thành 'des Waisenhauses Cô Ký Nhi'. |
| `ja` | 🔵 LOW | `title` | Chùa Tâm Ấn - Gia Lai \| Deep Culture | タムアン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Tâm Ấn - Gia Lai \| Deep Culture | 떰언 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
