# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/thap-tuong-long`

- **Route:** `/van-hoa/hai-phong/thap-tuong-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/thap-tuong-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__thap-tuong-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/thap-tuong-long | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/thap-tuong-long | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/thap-tuong-long | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/thap-tuong-long | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/thap-tuong-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/thap-tuong-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/thap-tuong-long | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | thuộc phường Đồ Sơn, thành phố Hải Phòng | 하이퐁시 도선坊에 속한 롱선산 정상에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn '도선坊에'. | 하이퐁시 도선동에 속한 롱선산 정상에 자리하고 있습니다. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Đền Bà Đế | バーデー祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='バーデー祠' \| Chuẩn H1='バー・デー廟' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Đền Bà Đế | 바데 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='바데 사당' \| Chuẩn H1='바데 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Đền Bà Đế | 婆帝祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='婆帝祠' \| Chuẩn H1='婆帝庙' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `en` | 🔵 LOW | `blocks[11]` | còn có nhà che hố khảo cổ và Chùa Tháp được xây dựng khang trang | includes a shelter for the archaeological pit and a spaciously built Chua Thap. | `untranslated_term` | Để sót 'Chua Thap' không dịch hoặc giải thích giữa câu tiếng Anh. | includes a shelter for the archaeological pit and a spaciously built Tower Pagoda (Chua Thap). |
| `ko` | 🔵 LOW | `title` | Tháp Tường Long - Hải Phòng \| Deep Culture | 뚜옹롱탑 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
