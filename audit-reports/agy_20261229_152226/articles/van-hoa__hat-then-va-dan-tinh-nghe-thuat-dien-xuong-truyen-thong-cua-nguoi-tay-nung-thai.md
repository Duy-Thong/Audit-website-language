# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai`

- **Route:** `/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(de.blocks)=25: Then-Gesang und Tính-Laute sind daher nicht nur eine Form der Aufführu | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(en.blocks)=25: Then singing and the tính lute are therefore not only a form of perfor | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(es.blocks)=25: El canto then y el đàn tính, por lo tanto, no son solo una forma de in | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(fr.blocks)=25: Le chant then et le đàn tính ne sont donc pas seulement une forme de r | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(ja.blocks)=25: したがって、thenの歌とđàn tínhは、芸術的価値を持つ演劇形式であるだけでなく、Tày、Nùng、Tháiの人々の文化的記憶を保存す | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(ko.blocks)=25: 따라서 뗀 노래와 딘띤은 예술적 가치가 있는 연행 형식일 뿐만 아니라 따이족, 눙족, 타이족의 문화적 기억을 간직하는 방식이기 | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=26: Hát then và đàn tính vì thế không chỉ là một hình thức diễn xướng có g | len(zh.blocks)=25: 因此，天琴演唱和天琴不仅是一种具有艺术价值的表演形式，也是岱依族、侬族、泰族保存文化记忆的方式。通过代代相传的琴声和唱词，社区的观念、知识和 | `index_shift` | Số phần tử mảng blocks lệch (25 so với 26 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | nắm vững lời ca, làn điệu, kỹ thuật sử dụng đàn tính | 노래 가사와 선율, 딘띤 사용 기술을掌握하고 있을 뿐만 아니라 | `mixed_script` | Lẫn chữ Hán (掌握) trực tiếp trong câu tiếng Hàn. **→ Gợi ý:** Thay 掌握하고 bằng 장악하고 (hoặc 숙지하고). |
