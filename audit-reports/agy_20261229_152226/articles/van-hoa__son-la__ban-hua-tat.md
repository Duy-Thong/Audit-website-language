# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/ban-hua-tat`

- **Route:** `/van-hoa/son-la/ban-hua-tat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/ban-hua-tat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__ban-hua-tat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/ban-hua-tat | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/ban-hua-tat | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/ban-hua-tat | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/ban-hua-tat | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/ban-hua-tat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/ban-hua-tat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/ban-hua-tat | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[11]` | Chợ đêm Mộc Châu | đêm Mộc Châu Market | `untranslated_fragment` | Leftover Vietnamese word 'đêm' ('night') in both headings[11] and blocks[19]. | Mộc Châu Night Market |
| `ja` | 🟠 HIGH | `headings[11]` | Chợ đêm Mộc Châu | đêm Mộc Châu市場 | `mixed_script` | Leftover Vietnamese word 'đêm' with diacritic mixed with Japanese '市場' in headings[11] and blocks[19]. | モクチャウ夜市 |
| `ja` | 🟠 HIGH | `headings[13]` | Hang Dơi | Dơi洞窟 | `mixed_script` | Accented Vietnamese word 'Dơi' mixed with Japanese '洞窟' in headings[13] and blocks[21]. | コウモリ洞窟（ハン・ゾイ） |
| `ko` | 🟠 HIGH | `blocks[8]` | xem múa khèn, thổi sáo, đàn môi | 켄 춤, 피리 불기, 입춤(단몽) 연주를 관람하며 | `mistranslation` | 'đàn môi' (jaw harp) is mistranslated as '입춤' (mouth dance) and '단몽' (typo for 단모이). | 켄 춤, 피리 불기, 구금(단모이) 연주를 관람하며 |
| `ko` | 🟠 HIGH | `headings[11]` | Chợ đêm Mộc Châu | đêm Mộc Châu 시장 | `mixed_script` | Leftover Vietnamese word 'đêm' with diacritic mixed with Korean '시장' in headings[11] and blocks[19]. | 목쩌우 야시장 |
| `ko` | 🟠 HIGH | `headings[13]` | Hang Dơi | Dơi 동굴 | `mixed_script` | Accented Vietnamese word 'Dơi' mixed with Korean '동굴' in headings[13] and blocks[21]. | 박쥐 동굴(항저이) |
| `zh` | 🟠 HIGH | `headings[11]` | Chợ đêm Mộc Châu | đêm Mộc Châu市场 | `mixed_script` | Leftover Vietnamese word 'đêm' with diacritic mixed with Chinese '市场' in headings[11] and blocks[19]. | 木州夜市 |
| `zh` | 🟠 HIGH | `headings[13]` | Hang Dơi | Dơi洞 | `mixed_script` | Accented Vietnamese word 'Dơi' mixed with Chinese '洞' in headings[13] and blocks[21]. | 蝙蝠洞 |
| `zh` | 🟡 MEDIUM | `headings[15]` | Đồn Mộc Lỵ | 木州屯 | `wrong_proper_name` | 'Mộc Lỵ' is mistranslated as '木州' (Mộc Châu) in headings[15] and blocks[23]. | 木吏屯 |
