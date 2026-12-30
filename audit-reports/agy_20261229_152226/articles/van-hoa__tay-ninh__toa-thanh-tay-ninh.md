# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/toa-thanh-tay-ninh`

- **Route:** `/van-hoa/tay-ninh/toa-thanh-tay-ninh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/toa-thanh-tay-ninh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__toa-thanh-tay-ninh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/toa-thanh-tay-ninh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings, blocks` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `CULTURAL_TERM` | Dịch xuyên suốt 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '떠이닌 성당' (nhà thờ Công giáo), gây hiểu nhầm nghiêm trọng về tôn giáo của công trình. | 떠이닌 성좌 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm寺 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Thiền Lâm) với chữ Hán tiếng Nhật (寺) và thiếu phần '(Chùa Gò Kén)'. | ティエンラム寺（ゴーケン寺） |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | `UNTRANSLATED` | Hai tên chùa ở mục địa điểm gần đây vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Nhật. | ロンチャウ・フオック・チュン・トゥー / リン・ソン・フオック・チュン・トゥー |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm 사찰 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Thiền Lâm) với tiếng Hàn (사찰). | 티엔럼 사찰 (고껜 사찰) |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | `UNTRANSLATED` | Hai tên chùa ở mục địa điểm gần đây vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Hàn. | 롱쩌우프억쭝뜨 / 린선프억쭝뜨 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Chùa Thiền Lâm (Chùa Gò Kén) | Thiền Lâm寺 | `MIXED_SCRIPT` | Trộn ký tự tiếng Việt có dấu (Thiền Lâm) với chữ Hán (寺) và thiếu phần '(Chùa Gò Kén)'. | 禅林寺（高棉丘寺） |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | Long Châu Phước Trung Tự / Linh Sơn Phước Trung Tự | `UNTRANSLATED` | Hai tên chùa ở mục địa điểm gần đây vẫn giữ nguyên tiếng Việt có dấu trong bản tiếng Trung. | 龙珠福中寺 / 灵山福中寺 |
| `en` | 🔵 LOW | `headings, blocks` | Chùa Quan Âm / Quan Âm Tự (2 mục ở ĐỊA ĐIỂM GẦN ĐÂY) | Quan Am Pagoda (1 mục) | `ARRAY_MISMATCH` | Mảng headings (14 vs 15) và blocks (21 vs 22) thiếu 1 phần tử ở mục Địa điểm gần đây vì 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục 'Quan Am Pagoda'. | Giữ đủ 2 mục tương ứng như bản gốc (ví dụ thêm 'Quan Am Tu' hoặc tách 'Quan Am Pagoda' và 'Quan Am Temple'). |
| `fr` | 🔵 LOW | `blocks[10]` | Hai bên mặt tiền là lầu chuông và lầu trống | De part et d'autre de la façade se trouvent le clocher et le tambour | `MISTRANSLATION` | 'le tambour' nghĩa là cái trống, thiếu từ 'tour' (lầu trống). | De part et d'autre de la façade se trouvent le clocher et la tour du tambour |
| `ja` | 🔵 LOW | `headings, blocks` | Chùa Quan Âm / Quan Âm Tự (2 mục ở ĐỊA ĐIỂM GẦN ĐÂY) | 観音寺 (1 mục) | `ARRAY_MISMATCH` | Mảng headings (14 vs 15) và blocks (21 vs 22) thiếu 1 phần tử ở mục Địa điểm gần đây do 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục '観音寺'. | Giữ đủ 2 mục tương ứng như bản gốc. |
| `zh` | 🔵 LOW | `headings, blocks` | Chùa Quan Âm / Quan Âm Tự (2 mục ở ĐỊA ĐIỂM GẦN ĐÂY) | 观音寺 (1 mục) | `ARRAY_MISMATCH` | Mảng headings (14 vs 15) và blocks (21 vs 22) thiếu 1 phần tử ở mục Địa điểm gần đây do 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục '观音寺'. | Giữ đủ 2 mục tương ứng như bản gốc. |
