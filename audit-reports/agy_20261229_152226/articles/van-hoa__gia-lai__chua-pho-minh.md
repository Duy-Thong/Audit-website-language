# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-pho-minh`

- **Route:** `/van-hoa/gia-lai/chua-pho-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-pho-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-pho-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-pho-minh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-pho-minh | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-pho-minh | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-pho-minh | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-pho-minh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description` | Chốn cửa Phật thanh tịnh và rộng rãi | Ein ruhiger und geräumiger Ort der Buddhismus | `grammar` | Sai ngữ pháp tiếng Đức: "Buddhismus" là danh từ giống đực, sở hữu cách phải dùng "des Buddhismus". | Ein ruhiger und geräumiger Ort des Buddhismus |
| `en` | 🟡 MEDIUM | `blocks[14]` | Tháp đôi | đôi Tower | `untranslated_word` | Từ "đôi" tiếng Việt bị sót chưa dịch và "Tower" bị chia số ít thay vì "Twin Towers". | Twin Towers |
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ Pagoda' \| Chuẩn H1='Nguyen Hue Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[7]` | Tháp đôi | đôi Tower | `untranslated_word` | Từ "đôi" tiếng Việt bị sót chưa dịch và "Tower" bị chia số ít thay vì "Twin Towers". | Twin Towers |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='グエン・フエ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn寺' \| Chuẩn H1='タムアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `headings[7]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Tháp đôi | đôi 탑 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với Hangul "탑". | 쌍탑 |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ 사찰' \| Chuẩn H1='응우옌후에 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn 사찰' \| Chuẩn H1='떰언 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `headings[7]` | Tháp đôi | đôi 탑 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với Hangul "탑". | 쌍탑 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nguyễn, Huệ寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Nguyễn Huệ | Nguyễn Huệ寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nguyễn Huệ' \| Thực tế='Nguyễn Huệ寺' \| Chuẩn H1='阮惠寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Tâm Ấn | Tâm Ấn寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tâm Ấn' \| Thực tế='Tâm Ấn寺' \| Chuẩn H1='心印寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ja` | 🔵 LOW | `title` | Chùa Phổ Minh - Gia Lai \| Deep Culture | 普明寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Phổ Minh - Gia Lai \| Deep Culture | 포민 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
