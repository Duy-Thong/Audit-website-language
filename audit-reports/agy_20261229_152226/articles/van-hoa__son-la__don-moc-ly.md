# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/don-moc-ly`

- **Route:** `/van-hoa/son-la/don-moc-ly`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/don-moc-ly
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__don-moc-ly.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/don-moc-ly | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/don-moc-ly | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/don-moc-ly | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/don-moc-ly | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/don-moc-ly | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/don-moc-ly | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/don-moc-ly | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title, description, h1, headings, blocks` | Đồn Mộc Lỵ | 木州屯 | `wrong_name` | Proper noun 'Mộc Lỵ' mistranslated as '木州' (Mộc Châu) throughout the article, conflating the fort with the town. | 莫里屯（或木里屯） |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Di tích Tây Tiến | Di tích Tây Tiến | `untranslated` | Nearby place name left untranslated in Vietnamese. | タイ・ティエン遺跡 |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Phượng Hoàng / Hang Dơi | Phượng Hoàng寺 / Dơi洞窟 | `mixed_script` | Vietnamese diacritics mixed with CJK characters in nearby places. | フオンホアン寺 / ハン・ゾイ |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[17]` | Khu du lịch Đồi Thông Bản Áng | 동이 통 반안 관광지 | `mistranslation` | 'Đồi Thông' (Pine Hill) corrupted to meaningless phonetic '동이 통' instead of translating. | 반앙 소나무 언덕 관광지 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Di tích Tây Tiến | Di tích Tây Tiến | `untranslated` | Nearby place name left untranslated in Vietnamese. | 떠이띠엔 유적지 |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Phượng Hoàng / Hang Dơi | Phượng Hoàng 사찰 / Dơi 동굴 | `mixed_script` | Vietnamese diacritics mixed with Hangul in nearby places. | 프엉호앙 사찰 / 항 도이 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Di tích Tây Tiến | Di tích Tây Tiến | `untranslated` | Nearby place name left untranslated in Vietnamese. | 西进遗迹 |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Phượng Hoàng / Hang Dơi | Phượng Hoàng寺 / Dơi洞 | `mixed_script` | Vietnamese diacritics mixed with CJK characters in nearby places. | 凤凰寺 / 蝙蝠洞 |
| `en` | 🔵 LOW | `headings[7], blocks[14]` | Di tích Tây Tiến | Di tích Tây Tiến | `untranslated` | Nearby place name left untranslated in Vietnamese. | Tay Tien Relic Site |
