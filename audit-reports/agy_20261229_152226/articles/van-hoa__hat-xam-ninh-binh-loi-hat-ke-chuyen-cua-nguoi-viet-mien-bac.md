# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac`

- **Route:** `/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; de.blocks[4] starts directly at heading 'Von der Legende über den Berufsahnen...'] | `missing_block` | de.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the German translation of vi.blocks[4] at de.blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; en.blocks[4] starts directly at heading 'From the legend of the craft's founder...'] | `missing_block` | en.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the English translation of vi.blocks[4] at en.blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; es.blocks[4] starts directly at heading 'De la leyenda sobre el fundador del oficio...'] | `missing_block` | es.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Spanish translation of vi.blocks[4] at es.blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; fr.blocks[4] starts directly at heading 'De la légende du fondateur du métier...'] | `missing_block` | fr.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the French translation of vi.blocks[4] at fr.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; ja.blocks[4] starts directly at heading '職人の祖に関する伝説から、かつてのハットサムの芸人集団まで'] | `missing_block` | ja.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Japanese translation of vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; ko.blocks[4] starts directly at heading '직업의 시조에 관한 전설에서 옛날의 삼(쌈) 공연 패거리까지'] | `missing_block` | ko.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Korean translation of vi.blocks[4] at ko.blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Hát xẩm là lối ca nhạc dân gian kể chuyện của người Việt ở miền Bắc... | [Missing lead paragraph; zh.blocks[4] starts directly at heading '从行业始祖的传说到昔日的盲人歌班'] | `missing_block` | zh.blocks has 28 items vs vi.blocks 29 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Chinese translation of vi.blocks[4] at zh.blocks[4]. |
| `zh` | 🟠 HIGH | `blocks[23]` | Con gái bà là Nguyễn Thị Mận đứng ra duy trì câu lạc bộ mang tên mẹ. | 她的女儿阮氏李出面维持以母亲命名的俱乐部。 | `wrong_person_name` | The person's name 'Nguyễn Thị Mận' is mistranslated as '阮氏李' (by translating 'mận' as plum '李'), changing her given name. **→ Gợi ý:** 她的女儿阮氏敏（Nguyễn Thị Mận）出面维持以母亲命名的俱乐部。 |
| `ja` | 🟡 MEDIUM | `blocks[25]` | tổ chức trải nghiệm xẩm định kỳ từ cuối năm 2023. | 2023年末から定期的にシン（Xẩm）の体験会を開催している。 | `wrong_transliteration` | 'Xẩm' is transliterated as 'シン' in blocks[25..27] instead of 'サム' (used in blocks[5..23]), which is phonetically incorrect. **→ Gợi ý:** Use 'サム（Xẩm）' consistently across blocks[25..27]. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | TS Vũ Diệu Trung dẫn tài liệu của Hội những người yêu hát xẩm. | 부 득 쭝(Vũ Diệu Trung) 박사는 삼(쌈) 노래를 사랑하는 사람들의 모임의 자료를 인용했다. | `wrong_person_name` | 'Vũ Diệu Trung' is incorrectly transliterated as '부 득 쭝' (in blocks[6], [7], [19]) instead of '부 지에우 쭝' (as used in blocks[26]). **→ Gợi ý:** Standardize the transliteration to '부 지에우 쭝(Vũ Diệu Trung)'. |
