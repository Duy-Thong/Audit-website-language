# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-hung-thien`

- **Route:** `/van-hoa/dong-thap/chua-hung-thien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-hung-thien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-hung-thien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-hung-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-hung-thien | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-hung-thien | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-hung-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-hung-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-hung-thien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-hung-thien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[11]` | đồng thời tổ chức nhiều hoạt động như Pháp hội Thiên Tăng, hội thi Pháp lạc | while also organizing many activities such as the Celestial Sangha Dharma Assembly | `mistranslation` | 'Pháp hội Thiên Tăng' (千僧法會 - pháp hội cúng dường/tập hợp một nghìn tăng ni) bị dịch nhầm 'Thiên' thành 'Celestial' (天 - trời). | Dịch thành 'Thousand-Sangha Dharma Assembly' (hoặc 'Thousand-Monastic Dharma Assembly'). |
| `es` | 🟡 MEDIUM | `blocks[11]` | đồng thời tổ chức nhiều hoạt động như Pháp hội Thiên Tăng, hội thi Pháp lạc | y al mismo tiempo organiza diversas actividades como la Ceremonia de los Devas | `mistranslation` | 'Pháp hội Thiên Tăng' (千僧法會) bị dịch nhầm thành 'Ceremonia de los Devas' (chư thiên). | Dịch thành 'Asamblea del Dharma de los Mil Monjes'. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | đồng thời tổ chức nhiều hoạt động như Pháp hội Thiên Tăng, hội thi Pháp lạc | 同時に天僧法会、法楽コンクール、慈善プログラムなど多くの活動を開催します。 | `mistranslation` | 'Pháp hội Thiên Tăng' (千僧法會) bị viết nhầm chữ '天' thay vì '千'. | Sửa '天僧法会' thành '千僧法会'. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | Năm 2022, chùa tổ chức khóa an cư cho 305 chư Ni nội tự; năm 2023 con số này tăng lên 345 người. Đến năm 2025, lễ tạ phá | 2022년, 사찰은 내자 305명의 비구니를 위한 안거 과정을 조직했으며, 2023년에는 이 숫자가 345명으로 증가했습니다. 2025년에는 흥티엔에서의 탁법 의례에 400명 이상의 수행자가 참여하여, 성의 하안(夏 | `hanzi_in_ko` | Lẫn chữ Hán (夏安居) trong văn bản tiếng Hàn. | Chuyển chữ Hán (夏安居) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | đồng thời tổ chức nhiều hoạt động như Pháp hội Thiên Tăng, hội thi Pháp lạc | 동시에 천상 승가 법회, 법락 대회, 자선 프로그램 등 다양한 활동을 조직합니다. | `mistranslation` | 'Pháp hội Thiên Tăng' (千僧法會) bị dịch nhầm 'Thiên' thành '천상' (天上 - cõi trời) thay vì '천' (千 - nghìn). | Sửa '천상 승가 법회' thành '천승 법회'. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | đồng thời tổ chức nhiều hoạt động như Pháp hội Thiên Tăng, hội thi Pháp lạc | 同时举办天僧法会、法乐比赛和慈善活动等多项活动。 | `mistranslation` | 'Pháp hội Thiên Tăng' (千僧法會) bị viết nhầm chữ '天' (trời) thay vì '千' (nghìn). | Sửa '天僧法会' thành '千僧法会'. |
| `ja` | 🔵 LOW | `title` | Chùa Hưng Thiền - Đồng Tháp \| Deep Culture | フン・ティエン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Hưng Thiền - Đồng Tháp \| Deep Culture | 흥티엔 사찰 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
