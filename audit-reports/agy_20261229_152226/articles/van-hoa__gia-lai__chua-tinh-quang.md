# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-tinh-quang`

- **Route:** `/van-hoa/gia-lai/chua-tinh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-tinh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-tinh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-tinh-quang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-tinh-quang | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-tinh-quang | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-tinh-quang | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-tinh-quang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0,2,3], blocks[2,4,5,7,11]` | Chùa Tịnh Quang | 뚜이프억 사원 | `wrong_name` | Toàn bộ bài viết dịch sai tên 'Chùa Tịnh Quang' thành '뚜이프억 사원' (Chùa Tuy Phước). | Sửa tất cả thành '띤꽝 사원' hoặc '정광사'. |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng Pagoda' \| Chuẩn H1='Thien Hung Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Bích Nam | Bích Nam Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bích Nam' \| Thực tế='Bích Nam Pagoda' \| Chuẩn H1='Bich Nam Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng寺' \| Chuẩn H1='ティエンフン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải寺' \| Chuẩn H1='ザック・ハイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Bích Nam | Bích Nam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bích Nam' \| Thực tế='Bích Nam寺' \| Chuẩn H1='ビックナム寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng 사찰' \| Chuẩn H1='티엔흥 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải 사찰' \| Chuẩn H1='자각해 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Bích Nam | Bích Nam 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bích Nam' \| Thực tế='Bích Nam 사찰' \| Chuẩn H1='빅남 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Thiên Hưng | Thiên Hưng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng寺' \| Chuẩn H1='天兴寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Giác Hải | Giác Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Giác Hải' \| Thực tế='Giác Hải寺' \| Chuẩn H1='觉海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Bích Nam | Bích Nam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bích Nam' \| Thực tế='Bích Nam寺' \| Chuẩn H1='碧南寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Tịnh Quang - Gia Lai \| Deep Culture | ティンクアン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Tịnh Quang - Gia Lai \| Deep Culture | 뚜이프억 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
