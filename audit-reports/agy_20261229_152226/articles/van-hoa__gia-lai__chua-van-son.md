# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-van-son`

- **Route:** `/van-hoa/gia-lai/chua-van-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-van-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-van-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-van-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[3], blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | 改名と仏教生活の構築の節目 - ヴァンソン寺の歴史は1900年頃に始まる。村民がフオンホイ亭を北東に移し、新しい土地に... | `array_mismatch` | Gộp tiêu đề headings[3] và đoạn văn blocks[7] vào cùng headings[3] và blocks[6], làm mảng blocks còn 22 phần tử (vi có 23). | Tách phần đoạn văn 1900年... ra thành blocks[7] riêng, chỉ giữ tiêu đề ở headings[3] và blocks[6]. |
| `ko` | 🟠 HIGH | `headings[3], blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | 개명과 불교 생활 건설의 이정표 - 반선사의 역사는 1900년경 마을 주민들이 흐엉호이 정사를 북동쪽으로 이전하고... | `array_mismatch` | Gộp tiêu đề headings[3] và đoạn văn blocks[7] vào cùng headings[3] và blocks[6], làm mảng blocks còn 22 phần tử (vi có 23). | Tách đoạn văn 1900년경... ra thành blocks[7] riêng, chỉ giữ tiêu đề ở headings[3] và blocks[6]. |
| `zh` | 🟠 HIGH | `headings[3], blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | 更名与建设佛教生活的里程碑 - 云山寺的历史始于约1900年，当时村民将香会亭迁往东北方向，并在新土地上建造了一... | `array_mismatch` | Gộp tiêu đề headings[3] và đoạn văn blocks[7] vào cùng headings[3] và blocks[6], làm mảng blocks còn 22 phần tử (vi có 23). | Tách đoạn văn 1900年... ra thành blocks[7] riêng, chỉ giữ tiêu đề ở headings[3] và blocks[6]. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Thiên Hưng | Thiên Hưng Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thiên Hưng' \| Thực tế='Thiên Hưng Pagoda' \| Chuẩn H1='Thien Hung Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | ĐỊA ĐIỂM GẦN ĐÂY | Tịnh Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Quang | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Giác Hải | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | ĐỊA ĐIỂM GẦN ĐÂY | Tịnh Quang 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Quang | Giác Hải 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Giác Hải | Thiên Hưng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | ĐỊA ĐIỂM GẦN ĐÂY | Tịnh Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Tịnh Quang | Giác Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Giác Hải | Thiên Hưng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5], blocks[8]` | Hòa thượng Thích Như Hòa, hiệu Tâm Ấn | 释如和和尚（法号心安） | `wrong_name` | Dịch sai pháp hiệu: 'Tâm Ấn' bị dịch thành '心安' (Tâm An) thay vì '心印'. | Sửa '法号心安' thành '法号心印'. |
| `zh` | 🟡 MEDIUM | `description` | Ngôi chùa trên đỉnh núi Long Bích với tầm nhìn ôm trọn hồ Nhơn Sơn thơ mộng. | （参考）位于龙山山顶的寺庙，可俯瞰诗意的仁山湖全景。 | `wrong_name` | Sai tên núi: 'núi Long Bích' bị dịch thành '龙山' (Long Sơn), thiếu chữ '壁' (Bích). | Sửa '龙山' thành '龙壁山'. |
| `ja` | 🔵 LOW | `title` | Chùa Vân Sơn - Gia Lai \| Deep Culture | ヴァンソン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Vân Sơn - Gia Lai \| Deep Culture | 반선사 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
