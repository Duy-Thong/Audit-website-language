# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-nguyen-hue`

- **Route:** `/van-hoa/gia-lai/chua-nguyen-hue`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-nguyen-hue
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-nguyen-hue.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-nguyen-hue | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-nguyen-hue | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-nguyen-hue | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-nguyen-hue | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-nguyen-hue | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-nguyen-hue | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-nguyen-hue | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[16]` | Tháp đôi | đôi Tower | `untranslated_word` | Từ "đôi" tiếng Việt bị sót chưa dịch và "Tower" bị chia số ít thay vì "Twin Towers". | Twin Towers |
| `en` | 🟡 MEDIUM | `headings[9]` | Tháp đôi | đôi Tower | `untranslated_word` | Từ "đôi" tiếng Việt bị sót chưa dịch và "Tower" bị chia số ít thay vì "Twin Towers". | Twin Towers |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh寺' \| Chuẩn H1='ミン・ティン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Long Khánh | Long Khánh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh寺' \| Chuẩn H1='ロンカイン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ja` | 🟡 MEDIUM | `headings[9]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh 사찰' \| Chuẩn H1='민찐 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Long Khánh | Long Khánh 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh 사찰' \| Chuẩn H1='롱카인 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Tháp đôi | đôi 탑 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với Hangul "탑". | 쌍탑 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Tháp đôi | đôi 탑 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với Hangul "탑". | 쌍탑 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Minh Tịnh | Minh Tịnh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Minh Tịnh' \| Thực tế='Minh Tịnh寺' \| Chuẩn H1='明净寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Long Khánh | Long Khánh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Long Khánh' \| Thực tế='Long Khánh寺' \| Chuẩn H1='隆庆寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Tháp đôi | đôi塔 | `mixed_script_untranslated` | Từ "đôi" tiếng Việt bị sót chưa dịch và trộn ký tự Latin có dấu với chữ Hán "塔". | 双塔 |
| `ja` | 🔵 LOW | `title` | Chùa Nguyễn Huệ - Gia Lai \| Deep Culture | グエン・フエ寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Nguyễn Huệ - Gia Lai \| Deep Culture | 응우옌후에 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
