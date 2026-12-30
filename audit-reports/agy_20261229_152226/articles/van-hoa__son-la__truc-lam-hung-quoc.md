# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/truc-lam-hung-quoc`

- **Route:** `/van-hoa/son-la/truc-lam-hung-quoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/truc-lam-hung-quoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__truc-lam-hung-quoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/truc-lam-hung-quoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/truc-lam-hung-quoc | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/truc-lam-hung-quoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `headings[3], blocks[6], blocks[8]` | hệ thống thờ tự | Kultursystem | `mistranslation` | Dịch 'hệ thống thờ tự' thành 'Kultursystem' (hệ thống văn hóa) thay vì hệ thống thờ tự/tế tự ('Kultsystem' hoặc 'Verehrungssystem'). | Kultsystem / Verehrungssystem |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa Trúc Lâm Hưng Quốc nằm tại phường Chiềng Sinh, tỉnh Sơn La. Chùa hiện là Trung tâm hành chính, văn hóa Phật giáo củ | 竹林兴国寺位于山罗省Chiềng Sinh坊。该寺目前是山罗省的佛教行政与文化中心，同时也是举办多项省级规模佛事活动的场所。凭借广阔的建筑面积和位于西北山区景观之中的地理位置，竹林兴国寺是山罗省值得关注的信仰活动、修行和心灵参观胜地。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 竹林兴国寺位于山罗省Chiềng | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
