# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/to-dinh-long-thien`

- **Route:** `/van-hoa/dong-nai/to-dinh-long-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/to-dinh-long-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__to-dinh-long-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/to-dinh-long-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/to-dinh-long-thien | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/to-dinh-long-thien | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/to-dinh-long-thien | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/to-dinh-long-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/to-dinh-long-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/to-dinh-long-thien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `untranslated_fragment` | Sót động từ tiếng Việt 'thờ' trước tên riêng ở headings[9] và blocks[18]. | Nguyen Huu Canh Temple |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='タインレオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `untranslated_fragment` | Sót động từ tiếng Việt 'thờ' trước tên riêng ở headings[9] và blocks[18]. | グエン・フー・カイン祠 |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Kiến trúc chữ Tam và những dấu tích còn lưu giữ | '삼(三)'자 건축과 남아 있는 흔적들 | `hanzi_in_ko` | Lẫn chữ Hán (三) trong văn bản tiếng Hàn. | Chuyển chữ Hán (三) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Tổ đình Long Thiền mang kiểu kiến trúc truyền thống chữ Tam, với các không gian chính được bố trí nối tiếp nhau. Qua nhi | 조당 롱티엔은 전통적인 '삼(三)'자 건축 양식으로, 주요 공간들이 연속적으로 배치되어 있다. 여러 차례의 중수를 거치면서도 이 사찰은 남부 고찰의 건축 및 장식 예술 요소를 간직하고 있다. | `hanzi_in_ko` | Lẫn chữ Hán (三) trong văn bản tiếng Hàn. | Chuyển chữ Hán (三) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương 사찰' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `untranslated_fragment` | Sót động từ tiếng Việt 'thờ' trước tên riêng ở headings[9] và blocks[18]. | 응우옌 흐우 까인 사당 |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `untranslated_fragment` | Sót động từ tiếng Việt 'thờ' trước tên riêng ở headings[9] và blocks[18]. | 阮有镜祠 |
| `ja` | 🔵 LOW | `title` | Tổ đình Long Thiền - Đồng Nai \| Deep Culture | 龍禅祖庭 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tổ đình Long Thiền - Đồng Nai \| Deep Culture | 조당 롱티엔 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
