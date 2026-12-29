# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-an-xa-den-dau-an`

- **Route:** `/van-hoa/hung-yen/den-an-xa-den-dau-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-an-xa-den-dau-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-an-xa-den-dau-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-an-xa-den-dau-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | thế kỷ XVI–XVII | 1617세기 | `number_date_error` | Missing range separator between 16 and 17, making it read as the 1617th century instead of 16th–17th centuries. | 16~17세기 |
| `de` | 🟡 MEDIUM | `blocks[8]` | câu ca "Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An" | dem Sprichwort „Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An“ | `untranslated_text` | The quoted Vietnamese folk verse is left completely untranslated inside the German sentence. | Translate the folk verse into German. |
| `en` | 🟡 MEDIUM | `blocks[6]` | đều được làm bằng gỗ tứ thiết vững chãi | are all made of sturdy four-iron wood | `cultural_term_mistranslation` | Literal calque of 'gỗ tứ thiết' (the four traditional precious ironwoods: đinh, lim, sến, táu); 'four-iron wood' is not a valid English term. | precious ironwood (tứ thiết) / four traditional hardwoods |
| `en` | 🟡 MEDIUM | `blocks[8]` | câu ca "Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An" | the folk verse "Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An" | `untranslated_text` | The quoted Vietnamese folk verse is left completely untranslated inside the English sentence. | Translate the folk verse into English (with optional Vietnamese original in parentheses). |
| `fr` | 🟡 MEDIUM | `blocks[8]` | câu ca "Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An" | le dicton « Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An » | `untranslated_text` | The quoted Vietnamese folk verse is left completely untranslated inside the French sentence. | Translate the folk verse into French. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | đều được làm bằng gỗ tứ thiết vững chãi | 모두 견고한 사철나무로 만들어졌지만 | `cultural_term_mistranslation` | '사철나무' is Euonymus japonicus (evergreen spindle tree), whereas 'gỗ tứ thiết' refers to the four precious ironwoods (đinh, lim, sến, táu). | 견고한 사철목(四鐵木, 4대 귀목)으로 |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Tỉnh Nam vui nhất phủ Giầy / Vui thì vui thật chẳng tày Đậu An | “南定省最热闹的是府邸/热闹虽热闹不及豆安” | `place_name_mistranslation` | The proper place name 'phủ Giầy' (Phủ Dầy in Nam Định) is mistranslated as generic '府邸' (mansion/official residence). | “南定省最热闹的是府鞋（Phủ Giầy）/热闹虽热闹不及豆安” |
