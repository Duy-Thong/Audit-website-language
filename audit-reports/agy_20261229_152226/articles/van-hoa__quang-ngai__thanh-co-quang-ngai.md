# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/thanh-co-quang-ngai`

- **Route:** `/van-hoa/quang-ngai/thanh-co-quang-ngai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/thanh-co-quang-ngai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__thanh-co-quang-ngai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/thanh-co-quang-ngai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/thanh-co-quang-ngai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/thanh-co-quang-ngai | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/thanh-co-quang-ngai | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/thanh-co-quang-ngai | 🔵 LOW | 3 | 0 | 0 | 3 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/thanh-co-quang-ngai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/thanh-co-quang-ngai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[7]` | xây bằng gạch, đá ong và vôi vữa tam hợp. | 벽돌, 라테라이트, 삼합회 모르타르로 지어졌다. | `mistranslation` | 'vôi vữa tam hợp' bị dịch nhầm thành '삼합회' (Hội Tam Hoàng - tổ chức tội phạm). | Sửa thành '삼합토 모르타르' hoặc '석회·모래·당밀을 섞은 전통 모르타르'. |
| `zh` | 🟠 HIGH | `blocks[12]` | Việc tên Cẩm Thành được chọn đặt cho phường mới sau sắp xếp hành chính năm 2025 | 2025年行政调整后，锦城之名被选为 new 坊的名称 | `language_mixing` | Sót từ tiếng Anh 'new' chưa dịch giữa câu tiếng Trung. | Sửa 'new 坊的名称' thành '新坊的名称'. |
| `es` | 🟡 MEDIUM | `blocks[11]` | có nhà rường cổ Việt, khu trưng bày văn hóa vật thể | que cuenta con una casa comunal antigua vietnamita, un área de exhibición de cultura material | `mistranslation` | 'nhà rường cổ Việt' (nhà gỗ truyền thống) bị dịch nhầm thành 'casa comunal' (đình làng). | Sửa thành 'casa tradicional vietnamita de madera (nhà rường)'. |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành 'バオリン寺' hoặc '保霊寺'. |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[16]` | Nhà thờ Quảng Ngãi | Quảng Ngãi大聖堂 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Nhật '大聖堂' trong phần địa điểm gần đây. | Đổi thành 'クアンガイ大聖堂'. |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bảo Linh | Bảo Linh 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn '사찰' trong phần địa điểm gần đây. | Đổi thành '바오린 사찰'. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[16]` | Nhà thờ Quảng Ngãi | Quảng Ngãi 대성당 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Hàn '대성당' trong phần địa điểm gần đây. | Đổi thành '꽝응아이 대성당'. |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' trong phần địa điểm gần đây. | Đổi thành '保灵寺'. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[16]` | Nhà thờ Quảng Ngãi | Quảng Ngãi大教堂 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với tiếng Trung '大教堂' trong phần địa điểm gần đây. | Đổi thành '广义大教堂'. |
| `en` | 🔵 LOW | `blocks[11]` | có nhà rường cổ Việt, khu trưng bày văn hóa vật thể | featuring a traditional Vietnamese rường house, a tangible cultural exhibition area | `untranslated_term` | Từ tiếng Việt có dấu 'rường' còn sót nguyên trong câu tiếng Anh. | Chuyển thành 'ruong house (traditional wooden frame house)' hoặc 'traditional Vietnamese wooden house'. |
| `fr` | 🔵 LOW | `blocks[11]` | có nhà rường cổ Việt, khu trưng bày văn hóa vật thể | avec une maison rường ancienne vietnamienne, un espace d'exposition du patrimoine matériel | `untranslated_term` | Sót từ tiếng Việt có dấu 'rường' trong câu tiếng Pháp. | Đổi thành 'maison traditionnelle en bois (nha ruong)'. |
| `fr` | 🔵 LOW | `blocks[7]` | xây bằng gạch, đá ong và vôi vữa tam hợp. | construite en briques, en pierres de latérite et en mortier de chaux et de tam hợp. | `untranslated_term` | Sót từ tiếng Việt có dấu 'tam hợp' và diễn đạt 'de chaux et de tam hợp' bị lặp/sai nghĩa. | Sửa thành 'en mortier de chaux traditionnel (tam hop)' hoặc giải thích rõ vữa tam hợp. |
| `fr` | 🔵 LOW | `blocks[8]` | và khu vực hành cung dành cho nhà vua khi kinh lý. | et la zone de hành cung réservée à l'empereur lors de ses tournées. | `untranslated_term` | Sót từ tiếng Việt có dấu 'hành cung' chưa dịch trong câu tiếng Pháp. | Dịch thành 'palais d'étape (hanh cung)' hoặc 'résidence impériale temporaire'. |
