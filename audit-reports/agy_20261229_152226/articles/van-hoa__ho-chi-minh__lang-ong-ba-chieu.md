# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/lang-ong-ba-chieu`

- **Route:** `/van-hoa/ho-chi-minh/lang-ong-ba-chieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/lang-ong-ba-chieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__lang-ong-ba-chieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/lang-ong-ba-chieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh Museum | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Lịch sử Thành phố Hồ Chí Minh' \| Thực tế='Lịch sử Thành phố Hồ Chí Minh Museum' \| Chuẩn H1='Ho Chi Minh City Museum of History' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Nghiêm' \| Thực tế='Vĩnh Nghiêm Pagoda' \| Chuẩn H1='Vinh Nghiem Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng Pagoda' \| Chuẩn H1='Ngoc Hoang Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | được bao quanh bởi tường đá ong. | 石灰岩の壁に囲まれています。 | `mistranslation` | Dịch sai vật liệu 'đá ong' (laterite) thành '石灰岩' (đá vôi). | ラテライトの壁に囲まれています。 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh博物館 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). | ホーチミン市歴史博物館 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). | ヴィンギエム寺 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). | ゴックホアン寺 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh 박물관 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. | 호찌민시 역사 박물관 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. | 빈응이엠 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. | 응옥호앙 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh | Lịch sử Thành phố Hồ Chí Minh博物馆 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 胡志明市历史博物馆 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Vĩnh Nghiêm | Vĩnh Nghiêm寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 永严寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 玉皇寺 |
| `ko` | 🔵 LOW | `title` | Lăng Ông Bà Chiểu - Hồ Chí Minh \| Deep Culture | 랑 옹 바 찌에우 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
