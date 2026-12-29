# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-giai-lam`

- **Route:** `/van-hoa/ha-tinh/chua-giai-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-giai-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-giai-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-giai-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-giai-lam | 🟠 HIGH | 8 | 1 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-giai-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-giai-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-giai-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-giai-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11], blocks[19]` | Chùa Phổ Độ | 포득사 | `wrong_name` | Sai tên chùa: "Phổ Độ" (普度) bị dịch thành "포득사" (Phổ Đức tự), đúng phải là "포도사". | 포도사 |
| `de` | 🟡 MEDIUM | `blocks[10]` | “Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi” | „Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi“ | `untranslated_term` | Để nguyên cả câu thơ tiếng Việt trong bản tiếng Đức mà không dịch nghĩa. | „Giai-Pagode, kühler Wind, klarer Mond / Wer dorthin geht, fühlt sich unbeschwert“ |
| `fr` | 🟡 MEDIUM | `blocks[10]` | “Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi” | « Chùa Giai gió mát trăng thanh / Ai đi đến đó, thấy mình thảnh thơi » | `untranslated_term` | Để nguyên cả câu thơ tiếng Việt trong bản tiếng Pháp mà không dịch nghĩa. | « Pagode Giai, vent frais, lune claire / Quiconque s'y rend se sent apaisé » |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cảm, Sơn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Cảm Sơn | Cảm Sơn 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Cảm Sơn' \| Thực tế='Cảm Sơn 사찰' \| Chuẩn H1='참선사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Thanh Quang | Thanh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Quang' \| Thực tế='Thanh Quang 사찰' \| Chuẩn H1='타인꽝 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Quang | Kim Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Quang' \| Thực tế='Kim Quang 사찰' \| Chuẩn H1='김광사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description, blocks[5]` | phường Hà Huy Tập | 하후이떱坊 | `mixed_script` | Trộn chữ Hán ("坊") vào giữa câu tiếng Hàn ("하후이떱坊"). | 하후이떱 방 |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[20]` | Chùa Triệu Sơn | 사오 찌에우선 | `mistranslation` | Sai từ loại: "Chùa" bị dịch nhầm thành "사오", đúng phải là "찌에우선 사찰" hoặc "조산사". | 찌에우선 사찰 |
| `ja` | 🔵 LOW | `headings[7..9], blocks[15..17]` | Chùa Cảm Sơn, Chùa Thanh Quang, Chùa Kim Quang | Cảm Sơn寺, Thanh Quang寺, Kim Quang寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 感山寺、清光寺、金光寺 |
| `ko` | 🔵 LOW | `title` | Chùa Giai Lam - Hà Tĩnh \| Deep Culture | 자이람 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7..9], blocks[15..17]` | Chùa Cảm Sơn, Chùa Thanh Quang, Chùa Kim Quang | Cảm Sơn寺, Thanh Quang寺, Kim Quang寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ("寺"). | 感山寺、清光寺、金光寺 |
