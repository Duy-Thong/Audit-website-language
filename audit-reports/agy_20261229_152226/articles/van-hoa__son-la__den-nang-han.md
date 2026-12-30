# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/den-nang-han`

- **Route:** `/van-hoa/son-la/den-nang-han`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/den-nang-han
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__den-nang-han.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-nang-han | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/den-nang-han | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/den-nang-han | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/den-nang-han | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-nang-han | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/den-nang-han | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/den-nang-han | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ祠 | `mixed_script` | Vietnamese diacritics mixed with CJK character in nearby places. | ハー祠 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | 観音像 |
| `ko` | 🟡 MEDIUM | `description, blocks[5], blocks[11]` | xã Quỳnh Nhai | 꾸인짜이현 | `mistranslation` | Administrative unit 'xã' (commune) mistranslated as '현' (district/huyện). | 꾸인냐이 면 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ 사당 | `mixed_script` | Vietnamese diacritic 'ạ' mixed with Hangul in nearby places. | 하 사당 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | 관음상 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | múa xòe ... đàn tính | 跳 xòe 舞 ... đàn tính | `untranslated` | Vietnamese terms with diacritics ('xòe', 'đàn tính') left untranslated in Chinese sentence. | 跳摆手舞 ... 天琴 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Hạ | Hạ庙 | `mixed_script` | Vietnamese diacritic 'ạ' mixed with CJK character in nearby places. | 下祠 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | 观音像 |
| `de` | 🔵 LOW | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | Quan-Âm-Statue |
| `en` | 🔵 LOW | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese in English UI. | Quan Am Statue |
| `es` | 🔵 LOW | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | Estatua de Guanyin |
| `fr` | 🔵 LOW | `headings[8], blocks[15]` | Tượng Quan Âm | Tượng Quan Âm | `untranslated` | Nearby place name left untranslated in Vietnamese. | Statue de Quan Âm |
| `ja` | 🔵 LOW | `headings[9], blocks[16]` | Linh Sơn Thủy Từ | Linh Sơn Thủy Từ | `untranslated` | Nearby place name left untranslated in Vietnamese (body uses リン・ソン・トゥイ・トゥ祠). | リン・ソン・トゥイ・トゥ祠 |
| `ko` | 🔵 LOW | `headings[9], blocks[16]` | Linh Sơn Thủy Từ | Linh Sơn Thủy Từ | `untranslated` | Nearby place name left untranslated in Vietnamese (body uses 린선투이뜨 사원). | 린선투이뜨 사원 |
| `zh` | 🔵 LOW | `headings[9], blocks[16]` | Linh Sơn Thủy Từ | Linh Sơn Thủy Từ | `untranslated` | Nearby place name left untranslated in Vietnamese. | 灵山水祠 |
