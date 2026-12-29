# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai`

- **Route:** `/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; de.blocks[4] starts directly at heading 'Ursprung und kultureller Raum der Then-Praxis'] | `missing_block` | de.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the German translation of vi.blocks[4] at de.blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; en.blocks[4] starts directly at heading 'Origin and cultural space of then practice'] | `missing_block` | en.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the English translation of vi.blocks[4] at en.blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; es.blocks[4] starts directly at heading 'Origen y espacio cultural de la práctica del then'] | `missing_block` | es.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Spanish translation of vi.blocks[4] at es.blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; fr.blocks[4] starts directly at heading 'Origine et espace culturel de la pratique du then'] | `missing_block` | fr.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the French translation of vi.blocks[4] at fr.blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; ja.blocks[4] starts directly at heading 'テン実践の起源と文化空間'] | `missing_block` | ja.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Japanese translation of vi.blocks[4] at ja.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; ko.blocks[4] starts directly at heading '땐 실천의 기원과 문화 공간'] | `missing_block` | ko.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Korean translation of vi.blocks[4] at ko.blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[18]` | không chỉ nắm giữ lời hát, làn điệu và kỹ thuật sử dụng đàn tính | 노래 가사와 선율, 딘띤 사용 기술을掌握하고 있을 뿐만 아니라 | `mixed_script` | Chinese characters '掌握' are mixed directly into the Korean sentence instead of Hangul '장악'. **→ Gợi ý:** Replace '掌握하고' with '숙지하고' or '장악하고'. |
| `zh` | 🟠 HIGH | `blocks` | Hát then là loại hình diễn xướng dân gian gắn với đời sống văn hóa, tín ngưỡng của người Tày, Nùng, Thái... | [Missing lead paragraph; zh.blocks[4] starts directly at heading 'Then实践的文化渊源与空间'] | `missing_block` | zh.blocks has 25 items vs vi.blocks 26 items because the lead paragraph (vi.blocks[4]) was omitted. **→ Gợi ý:** Insert the Chinese translation of vi.blocks[4] at zh.blocks[4]. |
| `ja` | 🟡 MEDIUM | `blocks[20]` | sau thời gian công tác trong Đoàn Văn hóa nghệ thuật Việt Bắc. | Đoàn Văn hóa nghệ thuật Việt Bắcでの勤務を経て遺産の伝承を続ける | `untranslated_term` | The troupe name 'Đoàn Văn hóa nghệ thuật Việt Bắc' is left untranslated in Vietnamese inside a Japanese sentence (and blocks[18..24] leave then/đàn tính/Tày, Nùng, Thái untransl... **→ Gợi ý:** Translate as 'ベトバック文化芸術団' and use consistent Japanese terms ('テン', 'ティン琴', 'タイー族、ヌン族、タイ族'). |
| `zh` | 🟡 MEDIUM | `blocks[21]` | hoạt động trao truyền nghệ thuật hát then, đàn tính | 介绍了天琴演唱和天琴艺术的传承活动 | `cultural_term_error` | Hát then (Then singing) is mistranslated as '天琴演唱' (tính lute singing), conflating 'then' with 'đàn tính' and creating redundancy ('天琴演唱和天琴'). **→ Gợi ý:** Translate 'hát then' consistently as '天琴歌' or '唱天（hát then）' and 'đàn tính' as '天琴'. |
| `de` | 🔵 LOW | `blocks[21]` | sau thời gian công tác trong Đoàn Văn hóa nghệ thuật Việt Bắc. | nach ihrer Tätigkeit in der Đoàn Văn hóa nghệ thuật Việt Bắc weiterhin weitergibt. | `untranslated_term` | The Vietnamese troupe name 'Đoàn Văn hóa nghệ thuật Việt Bắc' is left untranslated in a German sentence. **→ Gợi ý:** Translate as 'Kultur- und Kunstgruppe Việt Bắc'. |
