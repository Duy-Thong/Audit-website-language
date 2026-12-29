# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-mot-cot`

- **Route:** `/van-hoa/ha-noi/chua-mot-cot`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-mot-cot
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-mot-cot.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-mot-cot | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-mot-cot | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-mot-cot | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-mot-cot | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-mot-cot | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-mot-cot | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-mot-cot | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Hoàng thành Thăng Long | タンロン遺跡 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hoàng thành Thăng Long' \| Thực tế='タンロン遺跡' \| Chuẩn H1='タンロン皇城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Một Cột (tên chữ Diên Hựu Tự) là một trong những công trình kiến trúc Phật giáo tiêu biểu và là biểu tượng văn hóa | 못탑사(한자명 연우사)는 대표적인 불교 건축물 중 하나이자 하노이 수도(首都)의 문화적 상징입니다. 이 사찰은 1049년 리태종 왕 치세에 창건되었으며, 왕이 꿈에서 관음보살이 연꽃좌에 앉아 어린아이를 건네주는 모습 | `hanzi_in_ko` | Lẫn chữ Hán (都首) trong văn bản tiếng Hàn. | Chuyển chữ Hán (都首) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2], blocks[4..7]` | Chùa Một Cột | 못탑사 | `mistranslated_proper_noun` | Dịch sai "Một Cột" thành "못탑사" (một tháp?), mất nghĩa "một cột" (일주사). | 일주사 (못꼿 사원) |
| `zh` | 🟡 MEDIUM | `blocks[10]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Văn miếu Quốc Tử Giám | Văn miếu Quốc Tử Giám | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, miếu, Quốc, Tử) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Chùa Một Cột - Hà Nội \| Deep Culture | 못탑사 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
