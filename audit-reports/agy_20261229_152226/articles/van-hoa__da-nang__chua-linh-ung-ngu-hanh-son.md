# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son`

- **Route:** `/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-linh-ung-ngu-hanh-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm Pagoda' \| Chuẩn H1='Tu Tam Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `description` | Chùa Linh Ứng Ngũ Hành Sơn là ngôi cổ tự lâu đời nhất... | Le pagode Linh Ứng des Monts des Cinq Éléments est le plus ancien temple... | `grammar` | 'pagode' là danh từ giống cái, dùng 'Le pagode' là sai ngữ pháp (lặp lại ở blocks[5,7,8,10,11,12]). | Đổi 'Le pagode' thành 'La pagode'. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Tam Thai | Tam Thai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tam Thai' \| Thực tế='Tam Thai寺' \| Chuẩn H1='タムタイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Phía sau chùa là Động Tàng Chơn, rộng khoảng 7m, dài 10m, tạo thành một không gian tự nhiên liền kề với khu chùa. Chính | 사원 뒤편에는 탕쩐 동굴이 있으며, 너비 약 7m, 길이 10m로 사원 구역과 인접한 자연 공간을 이룹니다. 린응 사원의 정전은 일(一)자형 구조이며, 옆에는 조사당, 강당, 객실, 선방이 있습니다. 앞과 주변에는 | `hanzi_in_ko` | Lẫn chữ Hán (一) trong văn bản tiếng Hàn. | Chuyển chữ Hán (一) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Tam Thai | Tam Thai 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tam Thai' \| Thực tế='Tam Thai 사찰' \| Chuẩn H1='땀타이 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm 사찰' \| Chuẩn H1='뚜땀 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Thái Sơn | Thái Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Tam Thai | Tam Thai寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Tam Thai' \| Thực tế='Tam Thai寺' \| Chuẩn H1='三台寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Từ Tâm | Từ Tâm寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Từ Tâm' \| Thực tế='Từ Tâm寺' \| Chuẩn H1='慈心寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Thái Sơn | Thái Sơn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Sơn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Linh Ứng - Ngũ Hành Sơn - Đà Nẵng \| Deep Culture | リンウン寺 - 五行山 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Ứng - Ngũ Hành Sơn - Đà Nẵng \| Deep Culture | 린응 사원 - 응우하인선 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
