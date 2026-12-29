# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-vien-giac`

- **Route:** `/van-hoa/dong-nai/chua-vien-giac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-vien-giac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-vien-giac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-vien-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-vien-giac | 🟡 MEDIUM | 3 | 0 | 1 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-vien-giac | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-vien-giac | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-vien-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-vien-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-vien-giac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[22]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Viên Giác được cố Hòa thượng Thích Giải Chương khai sơn vào năm 1956. Ngôi chùa thuộc hệ phái Bắc tông và tông phon | 비엔자크 사원은 고(故) 틱 자이 쯔엉 화상에 의해 1956년 개산되었습니다. 이 사원은 북종 계통과 빈응히엠 종풍에 속하며, 이 전통은 북부에서 기원하여 전국 여러 지역에서 유지되고 있습니다. | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Tịnh xá Ngọc Đăng | Tịnh xá Ngọc Đăng | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ngọc, Đăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `headings[7], headings[9]` | Chùa Tịnh Nghiêm / Chùa Đại Phước | Tịnh Nghiêm寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | ティンギエム寺 / ダイフオック寺 |
| `ja` | 🔵 LOW | `title` | Chùa Viên Giác - Đồng Nai \| Deep Culture | ヴィエンザック寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `headings[7], headings[9]` | Chùa Tịnh Nghiêm / Chùa Đại Phước | Tịnh Nghiêm 사찰 / Đại Phước 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. | 띤응이엠 사찰 / 다이프억 사원 |
| `ko` | 🔵 LOW | `title` | Chùa Viên Giác - Đồng Nai \| Deep Culture | 비엔자크 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7], headings[9]` | Chùa Tịnh Nghiêm / Chùa Đại Phước | Tịnh Nghiêm寺 / Đại Phước寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | 净严寺 / 大福寺 |
