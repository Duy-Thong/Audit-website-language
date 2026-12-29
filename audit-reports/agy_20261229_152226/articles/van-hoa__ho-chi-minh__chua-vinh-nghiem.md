# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/chua-vinh-nghiem`

- **Route:** `/van-hoa/ho-chi-minh/chua-vinh-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/chua-vinh-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__chua-vinh-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟡 MEDIUM | 5 | 0 | 2 | 3 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/chua-vinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng Pagoda' \| Chuẩn H1='Ngoc Hoang Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Chantarangsay | Chantarangsay寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chantarangsay' \| Thực tế='Chantarangsay寺' \| Chuẩn H1='チャンタランサイ寺院' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物館 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物館) trong tiếng Nhật; nên dịch là 南部女性博物館. | 南部女性博物館 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Ngọc Hoàng) với chữ Hán (寺) trong tiếng Nhật; các bài khác dịch là 玉皇寺. | 玉皇寺 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Công trình do kiến trúc sư Nguyễn Bá Lăng thiết kế, với tổng thể bố cục theo dạng chữ “Công”, gồm Tam quan, Phật điện và | 이 공사는 건축가 응우옌 바 랑이 설계했으며, 전체 배치는 '공(工)'자 형태로 삼관문, 불전, 그리고 보탑 시스템으로 구성되어 있습니다. 삼관문은 굽이치는 기와지붕이 돋보이고, 불전은 웅장하게 설계되어 전통 양식의 | `hanzi_in_ko` | Lẫn chữ Hán (工) trong văn bản tiếng Hàn. | Chuyển chữ Hán (工) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Chantarangsay | Chantarangsay 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chantarangsay' \| Thực tế='Chantarangsay 사찰' \| Chuẩn H1='쩐따랑사이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ博物馆 | `mixed_script` | Trộn cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) với chữ Hán (博物馆); các bài khác dịch là 南部妇女博物馆. | 南部妇女博物馆 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt (Ngọc Hoàng) với chữ Hán (寺); các bài khác dịch là 玉皇殿. | 玉皇殿 |
| `ko` | 🔵 LOW | `headings[8], blocks[15]` | Bảo tàng Phụ nữ Nam Bộ | Phụ nữ Nam Bộ 박물관 | `untranslated_fragment` | Sót cụm từ tiếng Việt có dấu (Phụ nữ Nam Bộ) trong tiếng Hàn; các bài khác dịch là 남부 여성 박물관. | 남부 여성 박물관 |
| `ko` | 🔵 LOW | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `untranslated_fragment` | Sót tên tiếng Việt có dấu (Ngọc Hoàng) trong tiếng Hàn; các bài khác dịch là 옥황사. | 옥황사 |
| `ko` | 🔵 LOW | `title` | Chùa Vĩnh Nghiêm - Hồ Chí Minh \| Deep Culture | 빈응히엠 사원 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
