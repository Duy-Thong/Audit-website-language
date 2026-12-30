# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/hang-doi`

- **Route:** `/van-hoa/son-la/hang-doi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/hang-doi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__hang-doi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/hang-doi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/hang-doi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/hang-doi | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/hang-doi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/hang-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/hang-doi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/hang-doi | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[8]` | Hang còn được người Thái gọi là hang Sa Lai | La cueva también es llamada por los tailandeses cueva Sa Lai | `mistranslation` | 'người Thái' (Thai ethnic group in Vietnam) mistranslated as 'los tailandeses' (Thai nationals). | La cueva también es llamada por el pueblo thai cueva Sa Lai |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Vietnamese diacritics mixed with CJK character in nearby places. | フオンホアン寺 |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Di tích Tây Tiến / Đồn Mộc Lỵ | Di tích Tây Tiến / Đồn Mộc Lỵ | `untranslated` | Nearby place names left untranslated in Vietnamese. | タイ・ティエン遺跡 / モックリー屯 |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[17]` | Khu du lịch Đồi Thông Bản Áng | 동이 통 반안 관광지 | `mistranslation` | 'Đồi Thông' (Pine Hill) corrupted to meaningless phonetic '동이 통' instead of translating. | 반앙 소나무 언덕 관광지 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng 사찰 | `mixed_script` | Vietnamese diacritics mixed with Hangul in nearby places. | 프엉호앙 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Di tích Tây Tiến / Đồn Mộc Lỵ | Di tích Tây Tiến / Đồn Mộc Lỵ | `untranslated` | Nearby place names left untranslated in Vietnamese. | 떠이띠엔 유적지 / 목리 요새 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Vietnamese diacritics mixed with CJK character in nearby places. | 凤凰寺 |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Di tích Tây Tiến / Đồn Mộc Lỵ | Di tích Tây Tiến / Đồn Mộc Lỵ | `untranslated` | Nearby place names left untranslated in Vietnamese. | 西进遗迹 / 木里屯 |
| `en` | 🔵 LOW | `headings[8..9], blocks[15..16]` | Di tích Tây Tiến / Đồn Mộc Lỵ | Di tích Tây Tiến / Đồn Mộc Lỵ | `untranslated` | Nearby place names left untranslated in Vietnamese. | Tay Tien Relic Site / Moc Ly Fort |
