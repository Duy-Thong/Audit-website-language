# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu`

- **Route:** `/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-qua-ho-nam-quoc-thai-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟠 HIGH | 10 | 1 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description, blocks[5]` | xã Đức Thọ, tỉnh Hà Tĩnh | 하띤성 득터社에 있으며 | `mixed_script` | Trộn chữ Hán '社' vào giữa văn bản tiếng Hàn (Hangul). | Sửa '득터社' thành '득터사' hoặc '득터면'. |
| `en` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi Temple' \| Chuẩn H1='Cho Cui Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='タインレオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi祠 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi祠) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi祠' \| Chuẩn H1='チョークイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[23]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả祠 - Quan Hoàng Mười邸 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương 사찰' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi 사당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi 사당' \| Chuẩn H1='쩌꾸이 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Chùa Hang | 추아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='추아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[23]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả 사당 - Quan Hoàng Mười 저택 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả, Mười) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Chữ “Quả” và câu chuyện về một không gian tín ngưỡng đặc biệt | ‘과(果)’라는 글자와 특별한 신앙 공간에 관한 이야기 | `hanzi_in_ko` | Lẫn chữ Hán (果) trong văn bản tiếng Hàn. | Chuyển chữ Hán (果) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi庙 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi庙) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Đền Chợ Củi | Chợ Củi庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi庙' \| Chuẩn H1='集市柴祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[12], blocks[22]` | Chùa Hang | 香寺 | `wrong_name` | Nhầm 'Chùa Hang' (洞寺) với 'Chùa Hương' (香寺). | Sửa thành '洞寺'. |
| `ja` | 🔵 LOW | `headings[14], blocks[24]` | Đền Hồng Sơn | ホンソン寺 | `wrong_cultural_term` | Dùng '寺' (chùa Phật giáo) cho 'Đền' thay vì '廟' hoặc '祠'. | Sửa thành 'ホンソン廟' hoặc 'ホンソン祠'. |
| `ko` | 🔵 LOW | `title` | Chùa Quả - Hồ Nam Quốc Thái Tự - Hà Tĩnh \| Deep Culture | 과 사원 - 호남국태사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
