# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-thanh-luong`

- **Route:** `/van-hoa/ha-tinh/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 6 | 0 | 4 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[8]` | khánh thành Đại Hùng Bảo điện | le Grand Bouddha Hall (Đại Hùng Bảo điện) | `mixed_language` | Lẫn từ tiếng Anh 'Hall' trong câu tiếng Pháp. | Sửa thành 'la Grande Salle du Bouddha (Đại Hùng Bảo điện)'. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quả, Hồ, Quốc, Tự寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quả - Hồ Nam Quốc Thái Tự' \| Thực tế='Quả - Hồ Nam Quốc Thái Tự寺' \| Chuẩn H1='果寺 - 湖南国泰寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | ハン寺（洞窟寺院） | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='ハン寺（洞窟寺院）' \| Chuẩn H1='ハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quả, Hồ, Quốc, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quả - Hồ Nam Quốc Thái Tự' \| Thực tế='Quả - Hồ Nam Quốc Thái Tự 사찰' \| Chuẩn H1='과 사원 - 호남국태사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | 항 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='항 사찰' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Khu di tích Đại thi hào Nguyễn Du | Khu di tích Đại thi hào Nguyễn Du | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đại, Nguyễn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quả, Hồ, Quốc, Tự寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Quả - Hồ Nam Quốc Thái Tự | Quả - Hồ Nam Quốc Thái Tự寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Quả - Hồ Nam Quốc Thái Tự' \| Thực tế='Quả - Hồ Nam Quốc Thái Tự寺' \| Chuẩn H1='果寺 - 湖南国泰寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | 洞寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='洞寺' \| Chuẩn H1='杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | 清良寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清良寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🔵 LOW | `blocks[9]` | lầu chuông, lầu trống | el campanario, el tambor | `mistranslation` | Thiếu chữ 'torre del' cho 'lầu trống', chỉ dịch thành 'cái trống' (el tambor). | Sửa thành 'el campanario, la torre del tambor'. |
| `ja` | 🔵 LOW | `headings[12], blocks[22]` | Đền Chợ Củi | チョークイ寺 | `wrong_cultural_term` | Dùng '寺' (chùa) cho 'Đền' thay vì '廟' hoặc '祠'. | Sửa thành 'チョークイ祠' hoặc 'チョークイ廟'. |
| `ja` | 🔵 LOW | `headings[13], blocks[23]` | Đền Hồng Sơn | ホンソン寺 | `wrong_cultural_term` | Dùng '寺' (chùa) cho 'Đền' thay vì '廟' hoặc '祠'. | Sửa thành 'ホンソン廟' hoặc 'ホンソン祠'. |
| `ko` | 🔵 LOW | `title` | Chùa Thanh Lương - Hà Tĩnh \| Deep Culture | 타인르엉 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[12], blocks[22]` | Đền Chợ Củi | 集市柴祠 | `mistranslation` | Dịch nghĩa đen từng từ tên riêng 'Chợ Củi' thành '集市柴' (chợ củi). | Giữ tên riêng 'Chợ Củi庙' hoặc phiên âm phù hợp. |
