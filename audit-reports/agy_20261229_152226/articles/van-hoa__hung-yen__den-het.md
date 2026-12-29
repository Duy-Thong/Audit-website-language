# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-het`

- **Route:** `/van-hoa/hung-yen/den-het`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-het
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-het.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-het | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-het | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-het | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-het | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-het | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-het | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-het | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | quả cầu làm từ củ chuối hột nặng 8 – 10kg | 重さ8～10kgのホウレンソウの実で作られた玉 | `semantic_mistranslation` | 'củ chuối hột' (seeded banana corm/tuber) is mistranslated as 'ホウレンソウの実' (spinach fruit/seed). | 重さ8～10kgのタネバナナの根塊（チューオイホットの球根） |
| `zh` | 🟠 HIGH | `blocks[5]` | tức cửa Diêm Điền ngày nay | 即今日的沿海海口 | `place_name_mistranslation` | Proper place name 'Diêm Điền' is mistranslated as '沿海' (coastal). | 即今日的盐田（Diêm Điền）海口 |
| `zh` | 🟠 HIGH | `description` | Nằm bên bờ biển Diêm Điền xưa | 赫寺坐落于昔日沿海的沿海地带 | `place_name_mistranslation` | Proper place name 'Diêm Điền' is mistranslated as '沿海' (coastal), producing the nonsensical '昔日沿海的沿海地带'. | 赫寺坐落于昔日盐田（Diêm Điền）海滨 |
| `en` | 🟡 MEDIUM | `blocks[7]` | quả cầu làm từ củ chuối hột nặng 8 – 10kg | a ball made from a 8–10kg hột chuối tuber | `untranslated_text` | 'củ chuối hột' is left partially untranslated with inverted word order ('hột chuối tuber'). | an 8–10kg seeded wild banana tuber (củ chuối hột) |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm Craft Village | `untranslated_text` | Vietnamese phrase 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' is left untranslated in the nearby places heading (also in blocks[12]). | Dong Xam Silver Engraving Craft Village and Dong Xam Temple |
| `ja` | 🟡 MEDIUM | `blocks[5]` | cửa biển Đại Toàn | 大全体 | `place_name_mistranslation` | 'cửa biển' (estuary) is omitted and 'Đại Toàn' is literally rendered as '大全体' (great whole). | ダイトアン河口 |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm伝統工芸村 | `untranslated_text` | Vietnamese phrase 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' is left untranslated in the heading (also in blocks[12]). | ドンサム銀彫金伝統工芸村とドンサム祠 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | quả cầu làm từ củ chuối hột nặng 8 – 10kg | 8~10kg 무게의 쭈오이 홋 열매로 만든 공 | `semantic_mistranslation` | 'củ chuối hột' is a banana tuber/corm ('구근/뿌리'), not a fruit ('열매'), and '쭈오이 홋' is untranslated. | 8~10kg 무게의 씨바나나(쭈오이 홋) 뿌리로 만든 공 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm 공예 마을 | `untranslated_text` | Vietnamese phrase 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' is left untranslated in the heading (also in blocks[12]). | 동쌈 은세공 공예 마을 및 동쌈 사당 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | quả cầu làm từ củ chuối hột nặng 8 – 10kg | 一个8-10公斤重的薏苡薯制成的球 | `semantic_mistranslation` | 'củ chuối hột' (seeded banana tuber/corm) is mistranslated as '薏苡薯' (Job's tears yam). | 一个8-10公斤重的籽蕉块茎制成的球 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm | chạm Bạc Đồng Xâm và Đền Đồng Xâm工艺村 | `untranslated_text` | Vietnamese phrase 'chạm Bạc Đồng Xâm và Đền Đồng Xâm' is left untranslated in the heading (also in blocks[12]). | 同沁银雕工艺村与同沁祠 |
