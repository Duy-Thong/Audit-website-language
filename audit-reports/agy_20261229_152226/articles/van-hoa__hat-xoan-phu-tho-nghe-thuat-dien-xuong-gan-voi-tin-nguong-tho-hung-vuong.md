# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong`

- **Route:** `/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(de.blocks)=24: Die Bewahrung des Xoan-Gesangs liegt daher nicht nur in der Archivieru | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(en.blocks)=24: The preservation of hat xoan therefore does not lie only in archiving | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(es.blocks)=24: Por lo tanto, la conservación del hát xoan no reside únicamente en las | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(fr.blocks)=24: La préservation du hát xoan ne réside donc pas seulement dans les acti | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(ja.blocks)=24: したがって、ハット・ソアンの保存は、資料のアーカイブ化や祭りの機会における公演の開催にとどまるものではない。より重要なのは、遺産が共同体の中 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(ko.blocks)=24: 따라서 hát xoan의 보존은 자료 보관이나 축제 기간의 공연 기획에만 머물지 않는다. 더 중요하게는, 이 유산이 공동체 안 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=25: Việc bảo tồn hát xoan vì thế không chỉ nằm ở hoạt động lưu trữ tư liệu | len(zh.blocks)=24: 因此，唱春的保存不仅在于资料存档或节庆期间组织演出。更重要的是，遗产需要在社区中继续实践，各唱坊在此维持传统规矩并将艺术传给下一代。通过这种 | `index_shift` | Số phần tử mảng blocks lệch (24 so với 25 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
