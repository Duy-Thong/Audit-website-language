# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/dinh-doc-lap`

- **Route:** `/van-hoa/ho-chi-minh/dinh-doc-lap`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/dinh-doc-lap
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__dinh-doc-lap.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/dinh-doc-lap | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/dinh-doc-lap | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ngọc Hoàng' \| Thực tế='Ngọc Hoàng Pagoda' \| Chuẩn H1='Ngoc Hoang Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). | ゴックホアン寺（玉皇殿） |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物館 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hán (CJK) và không dịch 'Thành phố'. | ホーチミン市博物館 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Bảo tàng Chứng tích Chiến tranh | 전쟁 증적 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Chứng tích Chiến tranh' \| Thực tế='전쟁 증적 박물관' \| Chuẩn H1='전쟁 증거 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Bến Thành | 벤탄坊 | `mixed_script` | Lẫn chữ Hán (坊) vào giữa câu tiếng Hàn. | 벤탄동 |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Công trình nổi bật với bố cục cân đối, hệ thống cửa, lam và ô thoáng được sắp xếp hài hòa. Mặt bằng dinh được tạo theo h | 건축물은 균형 잡힌 배치와 조화롭게 배열된 창호, 차양, 환기구가 돋보입니다. 궁의 평면은 길상(吉)자 형태로 조성되어 좋은 의미를 담고 있습니다. 내부에는 경축실, 대연회실, 내각 회의실, 대통령 집무실을 비롯해 | `hanzi_in_ko` | Lẫn chữ Hán (吉) trong văn bản tiếng Hàn. | Chuyển chữ Hán (吉) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. | 응옥호앙 사찰 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh 박물관 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hangul và không dịch 'Thành phố'. | 호찌민시 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Chùa Ngọc Hoàng | Ngọc Hoàng寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 玉皇寺 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Thành phố Hồ Chí Minh | Thành phố Hồ Chí Minh博物馆 | `mixed_script` | Trộn cụm tiếng Việt có dấu với chữ Hán và không dịch 'Thành phố'. | 胡志明市博物馆 |
| `ko` | 🔵 LOW | `title` | Dinh Độc Lập - Hồ Chí Minh \| Deep Culture | 독립궁 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
