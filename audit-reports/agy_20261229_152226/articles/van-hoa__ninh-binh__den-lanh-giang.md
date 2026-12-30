# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/den-lanh-giang`

- **Route:** `/van-hoa/ninh-binh/den-lanh-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/den-lanh-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__den-lanh-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/den-lanh-giang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/den-lanh-giang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/den-lanh-giang | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/den-lanh-giang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | những đặc điểm của bố cục “nội công ngoại quốc”. | 「内 công 外 quốc」の配置の特徴を持って組織されている。 | `mixed_script` | Architectural term mixes CJK characters with untranslated accented Vietnamese words ('công', 'quốc'). | 「内工外国」の配置の特徴を持って組織されている。 |
| `zh` | 🟠 HIGH | `blocks[6]` | hệ thống thần điện thờ Mẫu của người Việt. | 越南人母神神电体系之间涵化过程的典型例证。 | `mistranslation` | 'thần điện' (pantheon/shrine) was mistranslated as '神电' (divine lightning/electricity) due to a homophone error. | 越南人母神神殿体系之间涵化过程的典型例证。 |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Khuôn viên đền được nhiều nguồn giới thiệu có quy mô khoảng 3.000 m², cửa đền hướng về phía sông Hồng. Khu đền chính gồm | 寺の敷地は多くの情報源によれば約3,000平方メートルで、寺の門は紅河の方に向いている。本堂区域は前祭、中祭、後宮の三棟からなり、合計約14間で、縦軸に沿って「内 công 外 quốc」の配置の特徴を持って組織されている。三関は八枚屋根の | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: quốc」の配置の特徴を持って組織されている。三関は八枚屋根の重檐式で建てられ、内部の建造物は伝統的な構造で瓦屋根のシステムと阮朝時代の芸術様式の多くの装飾モチーフを使用している。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Đền Lảnh Giang, tên chữ Lãnh Giang linh từ, hiện tọa lạc tại tổ dân phố Yên Lạc, phường Duy Tân, tỉnh Ninh Bình, bên bờ | 렌장 사원은 한자로 Lãnh Giang linh từ라 하며, 현재 닌빈성 주이떤坊 옌락 주거구역, 홍강 기슭에 자리하고 있다. 민간에서는 렌 사원 또는 꽌런 데 땀 사원이라고도 부른다. 1996년, 이 유적은 역사 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Lãnh, từ라 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | những đặc điểm của bố cục “nội công ngoại quốc”. | '내공외국(內公外國)' 배치의 특징을 보인다. | `wrong_cultural_term` | Wrong Hanja '公' used for 'công' in 'nội công ngoại quốc'; the architectural layout refers to the character '工'. | '내공외국(內工外國)' 배치의 특징을 보인다. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Đền còn được dân gian gọi là Đền Lảnh hay Đền Quan Lớn Đệ Tam. | 民间又称冷祠或三官大祠。 | `wrong_cultural_term` | 'Quan Lớn Đệ Tam' (Third Mandarin) was mistranslated as '三官大', which is garbled/truncated in Chinese. | 民间又称冷祠或第三大官祠。 |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Đền Lảnh Giang, tên chữ Lãnh Giang linh từ, hiện tọa lạc tại tổ dân phố Yên Lạc, phường Duy Tân, tỉnh Ninh Bình, bên bờ | 冷江祠，字名Lãnh Giang linh từ，现坐落于宁平省维新坊安乐居民组，红河岸边。民间又称冷祠或三官大祠。1996年，该遗迹因具有突出的历史、文化、建筑和信仰价值，被文化—信息部列为国家级遗迹。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 冷江祠，字名Lãnh, từ，现坐落于宁平省维新坊安乐居民组，红河岸边。民间又称冷祠或三官大祠。1996年，该遗迹因具有突出的历史、文化、建筑和信仰价值，被文化—信息部列为国家级遗迹。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
