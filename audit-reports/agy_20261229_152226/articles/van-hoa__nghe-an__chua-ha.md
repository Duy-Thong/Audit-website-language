# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-ha`

- **Route:** `/van-hoa/nghe-an/chua-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-ha | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-ha | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[18]` | ba pho tượng Phật bằng gỗ dâu nguyên khối | three Buddha statues made of solid jackfruit wood | `mistranslation` | Dịch sai chất liệu: 'gỗ dâu' (mulberry wood) bị dịch nhầm thành 'jackfruit wood' (gỗ mít). | three Buddha statues made of solid mulberry wood |
| `fr` | 🟠 HIGH | `headings[5], blocks[5..15]` | Chùa Hà được phục hồi... tọa lạc tại... đã trở thành... | Pagode Hà restauré... est situé... est devenu... | `grammar` | Sai giống ngữ pháp xuyên suốt bài: 'pagode' là danh từ giống cái trong tiếng Pháp nhưng lại chia toàn bộ động từ/tính từ ở giống đực (situé, restauré, reconstruit, devenu, associé, dégradé) và bỏ mạo từ 'La'. | La pagode Hà restaurée... est située... est devenue... |
| `de` | 🟡 MEDIUM | `blocks[15]` | Chùa Hà chính thức hạ móng xây dựng vào tháng 9/2019 | wurde Hà-Pagode im September 2019 offiziell gegründet | `mistranslation` | Dịch sai nghĩa: 'hạ móng xây dựng' (động thổ xây lại) bị dịch thành 'offiziell gegründet' (chính thức thành lập). | wurde im September 2019 offiziell mit dem Bau der Hà-Pagode begonnen |
| `es` | 🟡 MEDIUM | `blocks[15]` | lầu chuông, lầu trống | el campanario, el tambor | `omission` | Dịch thiếu chữ 'lầu' trong 'lầu trống', thành 'el tambor' (cái trống) thay vì tháp trống. | el campanario, la torre del tambor |
| `ja` | 🟡 MEDIUM | `headings[9..11], blocks[22..24]` | Làng Sen Quê Bác, Đền Chung Sơn, Chùa Đại Tuệ | Sen Quê Bác村, Chung Sơn祠, Đại Tuệ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Nhật/Hán ở mục địa điểm gần đây. | ランセン村, チュンソン祠, ダイ・トゥエ寺 |
| `ko` | 🟡 MEDIUM | `headings[9..11], blocks[22..24]` | Làng Sen Quê Bác, Đền Chung Sơn, Chùa Đại Tuệ | Sen Quê Bác 마을, Chung Sơn 사당, Đại Tuệ 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul ở mục địa điểm gần đây. | 센 마을, 쭝선 사당, 대혜사 |
| `zh` | 🟡 MEDIUM | `headings[9..11], blocks[22..24]` | Làng Sen Quê Bác, Đền Chung Sơn, Chùa Đại Tuệ | Sen Quê Bác村, Chung Sơn庙, Đại Tuệ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở mục địa điểm gần đây. | 莲村, 钟山祠, 大慧寺 |
