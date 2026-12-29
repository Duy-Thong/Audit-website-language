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
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(de.blocks)=30: Eine Saite der Mondlaute erklingt mitten im Hof des Palastes. Der Gesa | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(en.blocks)=30: A đàn nguyệt string vibrated in the temple courtyard. The vỉa chant fo | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(es.blocks)=30: Una cuerda de đàn nguyệt vibró en el patio del phủ. La frase de vỉa se | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(fr.blocks)=30: Une corde de đàn nguyệt vibre au milieu de la cour du palais. La phras | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(ja.blocks)=30: phủの中庭で、月琴の弦が一つ鳴り響いた。それに続いてvỉaの句が歌われ、祭りに向かう人々の足取りが緩やかになった。その響きは、Phủ Dầ | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(ko.blocks)=30: 사원 마당 한가운데에서 월금의 한 줄이 울린다. 그에 따라 노래 가사가 이어지고, 축제를 찾은 사람들의 발걸음이 느려진다. 그 | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=31: Một dây đàn nguyệt rung lên giữa sân phủ. Câu vỉa cất theo, bước chân | len(zh.blocks)=30: 一声月琴弦在府院中震颤响起。唱词随之而起，赶会人的脚步慢了下来。那余音仿佛是对往后多个春天的约定，届时Phủ Dầy将迎来更多新的歌声，而文 | `index_shift` | Số phần tử mảng blocks lệch (30 so với 31 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
