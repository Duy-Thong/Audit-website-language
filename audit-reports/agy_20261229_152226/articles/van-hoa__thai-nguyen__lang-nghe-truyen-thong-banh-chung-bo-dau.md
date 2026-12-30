# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau`

- **Route:** `/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__lang-nghe-truyen-thong-banh-chung-bo-dau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[8], blocks[22]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | 제915대대 박북(北太) 91부대 청년돌격대 60명 열사 국가역사유적지 | `wrong_name` | 'Bắc Thái' is mistranslated as '박북(北太)'; '北太' reads as '북태', not '박북'. | 제915대대 박타이(北太) 91부대 청년돌격대 60명 열사 국가역사유적지 |
| `en` | 🟡 MEDIUM | `headings[5], blocks[19]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam Museum | `untranslated_fragment` | Common noun phrase 'Văn hóa các Dân tộc Việt Nam' is left untranslated in English. | Museum of Cultures of Vietnam's Ethnic Groups |
| `en` | 🟡 MEDIUM | `headings[6], blocks[20]` | Chùa Ông(Hồng Long Tự) | Ông(Hong Long Tu) Pagoda | `mixed_language` | Mixed Vietnamese diacritic 'Ông' with unaccented 'Hong Long Tu' and missing space before parenthesis. | Ong Pagoda (Hong Long Tu) |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[19]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam博物館 | `mixed_script` | Untranslated Vietnamese phrase with diacritics mixed with Japanese '博物館'. | ベトナム各民族文化博物館 |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[20]` | Chùa Ông(Hồng Long Tự) | Ông寺 | `mixed_script` | Vietnamese word with diacritics 'Ông' mixed with Japanese kanji '寺'. | オン寺（ホンロン寺） |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[19]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam 박물관 | `mixed_script` | Untranslated Vietnamese phrase with diacritics mixed with Korean '박물관'. | 베트남 소수민족 문화 박물관 |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[20]` | Chùa Ông(Hồng Long Tự) | Ông 사찰 | `mixed_script` | Vietnamese word with diacritics 'Ông' mixed with Korean '사찰'. | 옹 사찰(홍롱사) |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[19]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam博物馆 | `mixed_script` | Untranslated Vietnamese phrase with diacritics mixed with Chinese '博物馆'. | 越南各民族文化博物馆 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[20]` | Chùa Ông(Hồng Long Tự) | Ông寺 | `mixed_script` | Vietnamese word with diacritics 'Ông' mixed with Chinese character '寺'. | 翁寺（红龙寺） |
