# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-tranh`

- **Route:** `/van-hoa/thanh-hoa/chua-tranh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-tranh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-tranh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-tranh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-tranh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-tranh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-tranh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-tranh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-tranh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title, h1, headings[0,2], blocks[2,4,5,7,8,10,13,14]` | Chùa Tranh | 쭈아찌에우 | `wrong_entity_name` | Dịch sai tên chùa xuyên suốt toàn bài: 'Chùa Tranh' bị viết thành '쭈아찌에우' (Chùa Chiêu) thay vì '쭈아짜인' hoặc '짜인 사원'. | Sửa tất cả '쭈아찌에우' thành '쭈아짜인' hoặc '짜인 사원'. |
| `zh` | 🟠 HIGH | `title, h1, headings[0,2], blocks[2,4,5,7,8,10,13,14]` | Chùa Tranh | 陈寺 | `wrong_entity_name` | Dịch sai tên chùa xuyên suốt toàn bài: 'Chùa Tranh' bị dịch nhầm thành '陈寺' (Chùa Trần). | Sửa '陈寺' thành '争寺' hoặc '庄寺' (Chùa Tranh). |
| `en` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Di tích Lam Kinh / Đền thờ Tống Duy Tân | Di tích Lam Kinh / thờ Tống Duy Tân Temple | `leftover_vietnamese` | Địa danh lân cận 'Di tích Lam Kinh' chưa dịch và 'Đền thờ Tống Duy Tân' dịch dở dang còn sót chữ 'thờ' tiếng Việt. | Sửa thành 'Lam Kinh Relic Site' và 'Tống Duy Tân Temple'. |
| `fr` | 🟡 MEDIUM | `description` | Ngôi chùa thanh tịnh ven sông | (Référence) Un pagode paisible au bord de la rivière | `grammar_error` | Sai giống ngữ pháp tiếng Pháp: 'pagode' là danh từ giống cái (une pagode), dùng sai mạo từ 'Un pagode'. | Sửa 'Un pagode paisible' thành 'Une pagode paisible'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Di tích Lam Kinh / Đền thờ Tống Duy Tân / Chùa Vồm | Di tích Lam Kinh / thờ Tống Duy Tân祠 / Vồm寺 | `mixed_script_untranslated` | Địa danh lân cận chưa dịch (Di tích Lam Kinh) hoặc dịch nửa vời còn sót tiếng Việt có dấu ('thờ Tống Duy Tân祠', 'Vồm寺'). | Sửa thành: ラムキン遺跡 / トン・ズイ・タン祠 / チュア・ヴォム. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Di tích Lam Kinh / Đền thờ Tống Duy Tân / Chùa Vồm | Di tích Lam Kinh / thờ Tống Duy Tân 사당 / Vồm 사찰 | `leftover_vietnamese` | Địa danh lân cận chưa dịch (Di tích Lam Kinh) hoặc còn sót từ tiếng Việt có dấu ('thờ Tống Duy Tân 사당', 'Vồm 사찰'). | Sửa thành: 람낀 유적지 / 똥주이떤 사당 / 사원 붐. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Di tích Lam Kinh / Đền thờ Tống Duy Tân / Chùa Vồm | Di tích Lam Kinh / thờ Tống Duy Tân庙 / Vồm寺 | `mixed_script_untranslated` | Địa danh lân cận chưa dịch (Di tích Lam Kinh) hoặc dịch nửa vời còn sót tiếng Việt có dấu ('thờ Tống Duy Tân庙', 'Vồm寺'). | Sửa thành: 蓝京遗迹 / 宋维新庙 / 拱门寺. |
