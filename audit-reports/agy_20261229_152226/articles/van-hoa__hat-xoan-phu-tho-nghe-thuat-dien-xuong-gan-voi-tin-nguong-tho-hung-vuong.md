# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong`

- **Route:** `/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; de.blocks[4] starts directly at heading 'Ursprung des Xoan-Gesangs und der Glaubensraum...'] | `missing_block` | de.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the German translation of vi.blocks[4] at de.blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; en.blocks[4] starts directly at heading 'Origin of hat xoan and the belief space...'] | `missing_block` | en.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the English translation of vi.blocks[4] at en.blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; es.blocks[4] starts directly at heading 'Origen del hát xoan y espacio de creencias...'] | `missing_block` | es.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Spanish translation of vi.blocks[4] at es.blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; fr.blocks[4] starts directly at heading 'Origine du hát xoan et espace de croyance...'] | `missing_block` | fr.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the French translation of vi.blocks[4] at fr.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; ja.blocks[4] starts directly at heading 'ハットソアンの起源と祖地の信仰空間'] | `missing_block` | ja.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Japanese translation of vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; ko.blocks[4] starts directly at heading '흐엉 쏜(Hát xoan)의 기원과 조상의 땅 지역의 신앙 공간'] | `missing_block` | ko.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Korean translation of vi.blocks[4] at ko.blocks[4]. |
| `ko` | 🟠 HIGH | `headings[1]` | Nguồn gốc hát xoan và không gian tín ngưỡng vùng đất Tổ | 흐엉 쏜(Hát xoan)의 기원과 조상의 땅 지역의 신앙 공간 | `wrong_transliteration` | 'Hát' (singing) is systematically mistransliterated as '흐엉' (Hương) throughout the Korean text ('흐엉 쏜' for 'hát xoan', '흐엉 둠' for 'Hát đúm'). **→ Gợi ý:** Use '핫 쏜(Hát xoan)' or '쏜 노래' (and '핫 둠' for 'Hát đúm') consistently. |
| `zh` | 🟠 HIGH | `blocks` | Hát xoan Phú Thọ là loại hình diễn xướng dân gian kết hợp ca hát, múa và nghi lễ tín ngưỡng... | [Missing lead paragraph; zh.blocks[4] starts directly at heading '唱春的起源与祖地信仰空间'] | `missing_block` | zh.blocks has 24 items vs vi.blocks 25 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Chinese translation of vi.blocks[4] at zh.blocks[4]. |
| `ja` | 🟡 MEDIUM | `blocks[22]` | các phường xoan còn sử dụng bản chép lời, tư liệu ghi âm và ghi hình | カオ・ソアンは歌詞の写本、録音・録画資料を用いて伝承の過程を支えている。 | `wrong_transliteration` | 'phường xoan' (translated as 'ソアン組' in blocks[7..21]) is mistransliterated as 'カオ・ソアン' in blocks[22] and [23]. **→ Gợi ý:** Replace 'カオ・ソアン' with 'ソアン組'. |
| `ko` | 🟡 MEDIUM | `blocks[23]` | lưu giữ những giá trị văn hóa của vùng đất Tổ. | Tổ 땅의 문화적 가치를 지켜 나간다. | `untranslated_term` | 'vùng đất Tổ' (translated as '조상의 땅' earlier) leaves 'Tổ' untranslated in blocks[23]. **→ Gợi ý:** 조상의 땅의 문화적 가치를 지켜 나간다. |
