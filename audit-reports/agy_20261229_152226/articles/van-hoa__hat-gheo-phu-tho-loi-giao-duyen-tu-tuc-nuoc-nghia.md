# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia`

- **Route:** `/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(de.blocks)=25: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | `index_shift` | Số phần tử mảng blocks lệch (25 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(en.blocks)=23: Legend has it that the timber raft for building the communal house lon | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(es.blocks)=25: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | `index_shift` | Số phần tử mảng blocks lệch (25 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(fr.blocks)=25: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | `index_shift` | Số phần tử mảng blocks lệch (25 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(ja.blocks)=23: 伝えられるところによれば、かつて亭を建てた木筏は、歌とともに押す幾多の手によって浅瀬から離れた。今日、社の児童たちが最初のゲオの句を練習する | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(ko.blocks)=25: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | `index_shift` | Số phần tử mảng blocks lệch (25 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Tương truyền, bè gỗ dựng đình năm xưa đã rời được chỗ cạn trong tiếng | len(zh.blocks)=23: 相传，当年建亭的木筏在歌声与众人齐推之下脱离了浅滩。今天，当社里的学生们练习唱出第一句逗歌时，那段深情之曲又有了新的接力者，将顺流驶向未来的 | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
