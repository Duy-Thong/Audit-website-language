# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo`

- **Route:** `/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(de.blocks)=24: Am Ufer des Lô-Flusses ruft leise die kleine Trommel, ein Gesang hebt | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(en.blocks)=24: On the Lô River wharf, a small drum softly calls, a verse rises and wa | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(es.blocks)=24: En el embarcadero del río Lô, el tambor pequeño llama suavemente, una | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(fr.blocks)=24: Sur le quai de la rivière Lô, le petit tambour appelle doucement, une | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(ja.blocks)=24: ローの川岸で、小さな太鼓の音がそっと呼びかけ、ひとつの歌が歌い出されて、応える人を待つ。返歌を望む人がいる限り、歌の掛け合いは開かれている。 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(ko.blocks)=24: 로강 나루터 위에서 작은 북소리가 조용히 사람을 부르고, 한 가락 노래가 시작되어 대답할 사람을 기다린다. 맞받아 답하고 싶은 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Trên bến sông Lô, tiếng trống con khẽ gọi, một câu hát cất lên rồi chờ | len(zh.blocks)=24: 在泸江码头，小鼓轻敲，一句歌声响起，等待有人回应。只要还有人想对唱，歌会便继续敞开。今天的课堂正把第一句应答教给孩子，让来年的庙会增添更多新 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
