# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/dinh-huong-canh`

- **Route:** `/van-hoa/phu-tho/dinh-huong-canh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/dinh-huong-canh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__dinh-huong-canh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/dinh-huong-canh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/dinh-huong-canh | 🟡 MEDIUM | 4 | 0 | 2 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/dinh-huong-canh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/dinh-huong-canh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/dinh-huong-canh | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | 12 headings / 20 blocks (8 địa điểm gần đây) | 7 headings / 15 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây cuối cùng trong cả headings và blocks: Đình Thổ Tang, Đền Ngự Dội, Thành cổ Sơn Tây, Đình Tây Đằng, Làng cổ Đường Lâm. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `zh` | 🟠 HIGH | `description, blocks[5]` | vua Ngô Xương Ngập, vua Ngô Xương Văn | 吴权帝、吴昌文帝 | `wrong_person_name` | Dịch nhầm tên nhân vật lịch sử: vua Ngô Xương Ngập (吴昌岌) bị đổi thành Ngô Quyền (吴权帝 - cha của Ngô Xương Ngập). | 吴昌岌帝、吴昌文帝 |
| `ja` | 🟡 MEDIUM | `blocks[7]` | các hiệp thợ ngoã Hương Canh | フオンカインの陶工組合 | `mistranslation` | 'thợ ngoã' là thợ lợp ngói/thợ nề (瓦職人), bị dịch nhầm thành '陶工' (thợ gốm). | フオンカインの瓦職人組合 |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[12..14]` | Chùa Tích Sơn / Chùa Hà Tiên / Đền Bắc Cung | Tích Sơn寺 / Hà Tiên寺 / Bắc Cung祠 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (寺, 祠) trong phần Địa điểm gần đây. | ティックソン寺 / ハーティエン寺 / バッククン祠 |
| `ko` | 🟡 MEDIUM | `description` | thế kỷ XVII – XVIII | 1718세기 | `typo` | Thiếu dấu gạch nối/ngã giữa 17 và 18 thành 'thế kỷ 1718'. | 17~18세기 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[12..14]` | Chùa Tích Sơn / Chùa Hà Tiên / Đền Bắc Cung | Tích Sơn 사찰 / Hà Tiên 사찰 / Bắc Cung 사당 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với Hangul trong phần Địa điểm gần đây. | 틱선 사찰 / 하띠엔 사찰 / 박꿍 사당 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[12..14]` | Chùa Tích Sơn / Chùa Hà Tiên / Đền Bắc Cung | Tích Sơn寺 / Hà Tiên寺 / Bắc Cung庙 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (寺, 庙) trong phần Địa điểm gần đây. | 积山寺 / 河仙寺 / 北宫庙 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Đình Thổ Tang | 土江亭 | `wrong_proper_noun` | Dịch sai âm Hán-Việt của 'Thổ Tang' (土桑/土唐) thành '土江' (Thổ Giang). | 土唐亭（或土桑亭） |
| `ko` | 🔵 LOW | `headings[11], blocks[19]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_proper_noun` | Phiên âm sai 'Đường Lâm' thành '동라암' (Đông La Am). | 드엉럼 고촌 |
| `ko` | 🔵 LOW | `headings[8], blocks[16]` | Đền Ngự Dội | 응오이 사원 | `wrong_proper_noun` | Phiên âm sai tên 'Ngự Dội' thành '응오이' (ngô-i). | 응으조이 사당 |
