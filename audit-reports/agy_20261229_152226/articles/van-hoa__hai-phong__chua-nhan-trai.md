# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-nhan-trai`

- **Route:** `/van-hoa/hai-phong/chua-nhan-trai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-nhan-trai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-nhan-trai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-nhan-trai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-nhan-trai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-nhan-trai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | Im Statuensystem der Pagode gibt es den Cửu Long-Turm sowie viele Buddha-Statuen. | `mistranslation` | Dịch sai "tòa Cửu Long" thành "Cửu Long-Turm" (tháp Cửu Long). **→ Gợi ý:** die Cửu-Long-Skulpturengruppe |
| `de` | 🟠 HIGH | `blocks[8]` | Không gian kiến trúc gắn kết với hệ thống thờ tự và những di vật được lưu giữ qua thời gian. | Der architektonische Raum ist mit dem Kultursystem und den im Laufe der Zeit erhaltenen Relikten verbunden. | `mistranslation` | Dịch nhầm "hệ thống thờ tự" thành "Kultursystem" (hệ thống văn hóa) thay vì hệ thống thờ cúng. **→ Gợi ý:** mit dem Kultsystem |
| `es` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | En el sistema de estatuas de la pagoda hay un edificio Cuu Long junto con muchas estatuas de Buda. | `mistranslation` | Dịch sai "tòa Cửu Long" (tượng/bệ thờ) thành "edificio Cuu Long" (tòa nhà). **→ Gợi ý:** hay un conjunto escultórico Cuu Long |
| `fr` | 🟠 HIGH | `blocks[12]` | Trong hệ thống tượng pháp của chùa có tòa Cửu Long cùng nhiều pho tượng Phật. | Dans le système de statues de la pagode, il y a la tour Cửu Long ainsi que de nombreuses statues de Bouddha. | `mistranslation` | Dịch sai "tòa Cửu Long" (tượng/bệ Cửu Long Phật đản sinh) thành "tour Cửu Long" (tháp Cửu Long). **→ Gợi ý:** il y a le groupe statuaire Cửu Long (des Neuf Dragons) |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với chữ Hán (寺). **→ Gợi ý:** ヴィン・ディン寺 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại thôn Nhân Trai, xã Kiến Hưng, thành phố Hải Phòng. | 하이퐁시 끼엔흥社 년짜이 마을에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán (社) vào giữa câu tiếng Hàn. **→ Gợi ý:** 하이퐁시 끼엔흥사 년짜이 마을에 위치해 있습니다. |
| `ko` | 🟡 MEDIUM | `description` | tại Xã Kiến Hưng, TP. Hải Phòng | 하이퐁시 끼엔흥社 | `mixed_script` | Trộn chữ Hán (社) vào giữa câu tiếng Hàn. **→ Gợi ý:** 하이퐁시 끼엔흥사 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với Hangul (사찰). **→ Gợi ý:** 빈딘 사원 |
| `zh` | 🟡 MEDIUM | `headings[14], blocks[26]` | Chùa Hang | hang寺 | `mixed_script` | Trộn chữ Latin viết thường (hang) với chữ Hán (寺). **→ Gợi ý:** 洞寺 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[20]` | Chùa Vĩnh Đình | Vĩnh Đình寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Vĩnh Đình) với chữ Hán (寺). **→ Gợi ý:** 永亭寺 |
