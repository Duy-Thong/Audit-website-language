# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/tinh-xa-ngoc-dang`

- **Route:** `/van-hoa/dong-nai/tinh-xa-ngoc-dang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/tinh-xa-ngoc-dang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__tinh-xa-ngoc-dang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/tinh-xa-ngoc-dang | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[9]` | Tên gọi “tịnh xá” cũng là một dấu ấn quen thuộc của Hệ phái Khất sĩ. | El nombre “pagoda” es también una huella familiar de la Orden Khất sĩ. | `cultural_term` | Dịch thuật ngữ đặc trưng 'tịnh xá' thành từ chung 'pagoda' ngay trong câu giải thích nguồn gốc tên gọi 'tịnh xá' của Hệ phái Khất sĩ, làm sai lệch hoàn toàn ý nghĩa văn hóa. | El nombre “tịnh xá” es también una huella familiar de la Orden Khất sĩ. |
| `es` | 🟡 MEDIUM | `blocks[22]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Nghiêm' \| Thực tế='Tịnh Nghiêm寺' \| Chuẩn H1='ティンギエム寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Viên Giác | Viên Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Viên Giác' \| Thực tế='Viên Giác寺' \| Chuẩn H1='ヴィエンザック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Phước寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Phước' \| Thực tế='Đại Phước寺' \| Chuẩn H1='ダイフオック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Nghiêm' \| Thực tế='Tịnh Nghiêm 사찰' \| Chuẩn H1='뚜이응이엠 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Viên Giác | Viên Giác 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Viên Giác' \| Thực tế='Viên Giác 사찰' \| Chuẩn H1='비엔자크 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Phước' \| Thực tế='Đại Phước 사찰' \| Chuẩn H1='다이프억 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description` | Khởi dựng từ thập niên 1930–1940 | 19301940년대에 세워졌으며 | `typo_number` | Thiếu dấu gạch nối/ngã giữa hai mốc năm 1930 và 1940, ghép liền thành '19301940'. | 1930~1940년대에 세워졌으며 |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Nghiêm | Tịnh Nghiêm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tịnh Nghiêm' \| Thực tế='Tịnh Nghiêm寺' \| Chuẩn H1='净严寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Viên Giác | Viên Giác寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Viên Giác' \| Thực tế='Viên Giác寺' \| Chuẩn H1='圆觉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Phước寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Đại Phước | Đại Phước寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Phước' \| Thực tế='Đại Phước寺' \| Chuẩn H1='大福寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture | ティンサー・ゴックダン - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture | 정사 응옥당 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
