# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-dai-giac`

- **Route:** `/van-hoa/dong-nai/chua-dai-giac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-dai-giac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-dai-giac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-dai-giac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-dai-giac | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-dai-giac | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-dai-giac | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-dai-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-dai-giac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-dai-giac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `en` | 🟡 MEDIUM | `headings[8]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. | Nguyễn Hữu Cảnh Temple |
| `es` | 🟡 MEDIUM | `blocks[20]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thất, Phủ, Cổ, Miếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông - Thất Phủ Cổ Miếu' \| Thực tế='Ông - Thất Phủ Cổ Miếu寺' \| Chuẩn H1='オング寺 - 七府古廟' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[8]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. | グエン・フー・カイン祠 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thất, Phủ, Cổ, Miếu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông - Thất Phủ Cổ Miếu' \| Thực tế='Ông - Thất Phủ Cổ Miếu 사찰' \| Chuẩn H1='오공사 - 칠부고묘' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[8]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. | 응우옌 흐우 까인 사당 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Hoàng Ân Cổ Tự | Hoàng Ân Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thất, Phủ, Cổ, Miếu寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Ông - Thất Phủ Cổ Miếu' \| Thực tế='Ông - Thất Phủ Cổ Miếu寺' \| Chuẩn H1='翁寺 - 七府古庙' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. | 阮有镜庙 |
| `ja` | 🔵 LOW | `title` | Chùa Đại Giác - Đồng Nai \| Deep Culture | ダイギアック寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Đại Giác - Đồng Nai \| Deep Culture | 다이각 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
