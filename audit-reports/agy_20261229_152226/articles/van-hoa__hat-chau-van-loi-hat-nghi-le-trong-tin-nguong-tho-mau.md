# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau`

- **Route:** `/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to 'Die Entstehung und die Höhen und Tiefen der Chầu-văn-Kunst'] | `array_mismatch` | de blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the German translation of vi blocks[4] at blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to 'The Formation and Vicissitudes of Chầu Văn Art'] | `array_mismatch` | en blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the English translation of vi blocks[4] at blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to 'El proceso de formación y los altibajos del arte del chầu văn'] | `array_mismatch` | es blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the Spanish translation of vi blocks[4] at blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to 'Le processus de formation et les vicissitudes de l'art du chầu văn'] | `array_mismatch` | fr blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the French translation of vi blocks[4] at blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to 'チャウヴァン芸術の形成過程と浮き沈み'] | `array_mismatch` | ja blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the Japanese translation of vi blocks[4] at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to '차우반 예술의 형성 과정과 그 부침'] | `array_mismatch` | ko blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the Korean translation of vi blocks[4] at blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Hát chầu văn, hay hát văn, là lối hát nghi lễ của người Việt, gắn với hầu đồng và tín ngưỡng thờ Mẫu... | [blocks[4] jumps directly to '朝文艺术的形成过程与兴衰变迁'] | `array_mismatch` | zh blocks has 30 items vs 31 in vi: the intro paragraph vi blocks[4] ('Hát chầu văn, hay hát văn...') is completely omitted, shifting all subsequent blocks by 1. **→ Gợi ý:** Insert the Chinese translation of vi blocks[4] at blocks[4]. |
| `de` | 🟡 MEDIUM | `blocks[24]` | Những người có kinh nghiệm hướng dẫn thế hệ trẻ cách luyến láy, giữ nhịp phách và phối hợp với nhạc cụ. | Erfahrene Personen unterweisen die jüngere Generation in der Kunst des Luyến láy... | `untranslated_term` | Vietnamese musical term 'luyến láy' (vocal ornamentation) is left untranslated in German without explanation. **→ Gợi ý:** ...in der Kunst der Stimmverzierung (Luyến láy)... |
| `ko` | 🟡 MEDIUM | `blocks[24]` | Những người có kinh nghiệm hướng dẫn thế hệ trẻ cách luyến láy, giữ nhịp phách và phối hợp với nhạc cụ. | 경험이 있는 사람들이 젊은 세대에게 련라위 기법, 박자 유지, 악기와의 협주법을 지도했다. | `mistranslation` | Vietnamese musical/vocal term 'luyến láy' (vocal ornamentation/melisma) is transliterated as meaningless '련라위' instead of being translated. **→ Gợi ý:** ...젊은 세대에게 장식음(련라이) 기법, 박자 유지... |
| `ko` | 🔵 LOW | `blocks[28]` | Kết quả ghi nhận 245 cung văn, 246 thanh đồng, 162 nhạc công và 287 di tích thực hành. | 그 결과 245명의 궁반, 246명의 동자, 162명의 악사, 287곳의 실천 유적이 확인되었다. | `inconsistent_terminology` | 'cung văn' and 'thanh đồng' are translated as '궁반' and '동자' here, inconsistent with '꿍반' and '타인동' used throughout the rest of the article. **→ Gợi ý:** 그 결과 245명의 꿍반, 246명의 타인동... |
| `zh` | 🔵 LOW | `blocks[26]` | Sáng 1/12/2026, một chương trình giao lưu, thực hành diễn ra tại phủ Vân Cát, thuộc Phủ Dầy. | 2026年12月1日上午，一场交流与实践活动在Phủ Dầy所属的Vân Cát府举行。 | `inconsistent_terminology` | Place names 'Phủ Dầy' and 'Vân Cát' (and 'Nam Định' in blocks[28]) are left in Vietnamese here despite being translated as '府邸', '云葛府', and '南定' earlier in the article. **→ Gợi ý:** ...在府邸所属的云葛府举行。 |
