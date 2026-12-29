# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai`

- **Route:** `/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(de.blocks)=23: Der hát dô-Gesang muss heute nicht mehr 36 Jahre lang auf sein Erkling | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(en.blocks)=23: Today, the hát dô songs no longer have to wait 36 years to be sung. Ea | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(es.blocks)=23: Hoy, las canciones de hát dô ya no tienen que esperar 36 años para ser | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(fr.blocks)=23: Aujourd'hui, le chant dô n'a plus à attendre 36 ans pour s'élever. Cha | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(ja.blocks)=23: hát dô の歌は、もはや36年待たなければ歌えないものではない。Khánh Xuân 祠の前で扇が開かれるたびに、豊作を願う歌は聴く人に | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(ko.blocks)=23: 핫 도(hát dô) 노래는 이제 36년을 기다려야만 들려줄 수 있는 것이 아니다. 카인쑤언(Khánh Xuân) 사당 앞에서 | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=24: Câu hát dô nay không còn phải đợi 36 năm mới được cất lên. Mỗi lần chi | len(zh.blocks)=23: 如今，hát dô歌词不再需要等待36年才能唱响。每当扇子在庆春祠前展开，祈 season 的歌声又多了一次抵达听众的机会，并继续走向未来的 | `index_shift` | Số phần tử mảng blocks lệch (23 so với 24 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
