# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-tinh-nghiem`

- **Route:** `/van-hoa/dong-nai/chua-tinh-nghiem`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-tinh-nghiem
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-tinh-nghiem.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-tinh-nghiem | 🟡 MEDIUM | 3 | 0 | 1 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-tinh-nghiem | 🟠 HIGH | 5 | 1 | 2 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-tinh-nghiem | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-tinh-nghiem | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-tinh-nghiem | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1` | Chùa Tịnh Nghiêm | 뚜이응이엠 사찰 | `wrong_name` | Phiên âm sai tên chùa: "Tịnh" bị phiên âm thành "뚜이" (giống Tuy/Tùy) thay vì "띤" hoặc Hán-Hàn "정엄사". | 띤응이엠 사찰 (hoặc 정엄사) |
| `es` | 🟡 MEDIUM | `blocks[24]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Tịnh Nghiêm do cố Hòa thượng Thích Độ Lượng khai sơn vào năm 1964. Từ một cơ sở tu học được hình thành trong giai đ | 뚜이응이엠 사찰은 1964년 고(故) 틱 도르엉 화상에 의해 창건되었습니다. 비엔호아가 인구와 도시 측면에서 발전하던 시기에 형성된 수행 시설에서 시작하여, 이 사찰은 점차 지역 불자들의 종교 활동 장소가 되었습니다 | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | ヴィエンザック寺 / ダイフオック寺 |
| `ja` | 🔵 LOW | `title` | Chùa Tịnh Nghiêm - Đồng Nai \| Deep Culture | ティンギエム寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác 사찰 / Đại Phước 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. | 비엔자크 사원 / 다이프억 사원 |
| `ko` | 🔵 LOW | `title` | Chùa Tịnh Nghiêm - Đồng Nai \| Deep Culture | 뚜이응이엠 사찰 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7], headings[9]` | Chùa Viên Giác / Chùa Đại Phước | Viên Giác寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | 圆觉寺 / 大福寺 |
