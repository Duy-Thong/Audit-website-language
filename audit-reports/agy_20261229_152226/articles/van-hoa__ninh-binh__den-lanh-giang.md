# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/den-lanh-giang`

- **Route:** `/van-hoa/ninh-binh/den-lanh-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/den-lanh-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__den-lanh-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/den-lanh-giang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/den-lanh-giang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/den-lanh-giang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | những đặc điểm của bố cục “nội công ngoại quốc”. | 「内 công 外 quốc」の配置の特徴を持って組織されている。 | `mixed_script` | Architectural term mixes CJK characters with untranslated accented Vietnamese words ('công', 'quốc'). | 「内工外国」の配置の特徴を持って組織されている。 |
| `zh` | 🟠 HIGH | `blocks[6]` | hệ thống thần điện thờ Mẫu của người Việt. | 越南人母神神电体系之间涵化过程的典型例证。 | `mistranslation` | 'thần điện' (pantheon/shrine) was mistranslated as '神电' (divine lightning/electricity) due to a homophone error. | 越南人母神神殿体系之间涵化过程的典型例证。 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | những đặc điểm của bố cục “nội công ngoại quốc”. | '내공외국(內公外國)' 배치의 특징을 보인다. | `wrong_cultural_term` | Wrong Hanja '公' used for 'công' in 'nội công ngoại quốc'; the architectural layout refers to the character '工'. | '내공외국(內工外國)' 배치의 특징을 보인다. |
| `ko` | 🟡 MEDIUM | `description` | tổ dân phố Yên Lạc, phường Duy Tân, tỉnh Ninh Bình | 닌빈성 주이떤坊 옌락 주거구역 | `mixed_script` | Hanja character '坊' is mixed directly after Hangul '주이떤' instead of using Hangul '방'. | 닌빈성 주이떤 방 옌락 주거구역 |
| `ko` | 🟡 MEDIUM | `description` | phò tá Hùng Duệ Vương chống quân Thục | 쭉(蜀)군에 맞서 싸운 훙주에브엉(雄睿王)을 도운 | `wrong_proper_noun` | Sino-Korean reading of 蜀 (Thục) is '촉', not '쭉'. | 촉(蜀)군에 맞서 싸운 훙주에브엉(雄睿王)을 도운 |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Đền còn được dân gian gọi là Đền Lảnh hay Đền Quan Lớn Đệ Tam. | 民间又称冷祠或三官大祠。 | `wrong_cultural_term` | 'Quan Lớn Đệ Tam' (Third Mandarin) was mistranslated as '三官大', which is garbled/truncated in Chinese. | 民间又称冷祠或第三大官祠。 |
