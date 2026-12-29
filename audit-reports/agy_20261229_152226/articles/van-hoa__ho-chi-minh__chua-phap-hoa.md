# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-phap-hoa`

- **Route:** `/van-hoa/ho-chi-minh/chua-phap-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-phap-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-phap-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-phap-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-phap-hoa | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-phap-hoa | 🟡 MEDIUM | 4 | 0 | 1 | 3 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-phap-hoa | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | tọa lạc tại số 870 đường Trường Sa, phường Nhiêu Lộc, Thành phố Hồ Chí Minh | 坐落于胡志明市饶禄坊长征路870号 | `wrong_place_name` | Dịch sai tên đường: 'đường Trường Sa' bị dịch thành '长征路' (đường Trường Chinh). | 坐落于胡志明市饶禄坊长沙路870号 |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Nghiêm' \| Thực tế='Vĩnh Nghiêm Pagoda' \| Chuẩn H1='Vinh Nghiem Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Chantarangsay | Chantarangsay寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chantarangsay' \| Thực tế='Chantarangsay寺' \| Chuẩn H1='チャンタランサイ寺院' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物館 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物館) trong tiếng Nhật; các bài khác dịch là 南部女性博物館. | 南部女性博物館 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Vĩnh Nghiêm) với chữ Hán (寺) trong tiếng Nhật; các bài khác dịch là ヴィンギエム寺. | ヴィンギエム寺 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Chantarangsay | Chantarangsay 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chantarangsay' \| Thực tế='Chantarangsay 사찰' \| Chuẩn H1='쩐따랑사이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物馆 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物馆); các bài khác dịch là 南部妇女博物馆. | 南部妇女博物馆 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Vĩnh Nghiêm) với chữ Hán (寺); các bài khác dịch là 永严寺. | 永严寺 |
| `ko` | 🔵 LOW | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ 박물관 | `untranslated_fragment` | Sót cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) trong tiếng Hàn; các bài khác dịch là 남부 여성 박물관. | 남부 여성 박물관 |
| `ko` | 🔵 LOW | `headings[9], blocks[16]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm 사찰 | `untranslated_fragment` | Sót tên tiếng Việt có dấu (Vĩnh Nghiêm) trong tiếng Hàn; các bài khác dịch là 빈응히엠 사원. | 빈응히엠 사원 |
| `ko` | 🔵 LOW | `title` | Chùa Pháp Hoa - Hồ Chí Minh \| Deep Culture | 파프화 사원 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
