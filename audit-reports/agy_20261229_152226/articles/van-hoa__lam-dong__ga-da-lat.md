# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/ga-da-lat`

- **Route:** `/van-hoa/lam-dong/ga-da-lat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/ga-da-lat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__ga-da-lat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/ga-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/ga-da-lat | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/ga-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/ga-da-lat | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/ga-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/ga-da-lat | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/ga-da-lat | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[8], blocks[15]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `cultural_mistranslation` | 'Dinh I Bảo Đại' is a royal palace/mansion, not a village communal house ('casa comunal'). | Palacio I Bảo Đại |
| `ja` | 🟡 MEDIUM | `blocks[6]` | ...được liên tưởng đến ba đỉnh núi Langbiang và dáng mái nhà rông Tây Nguyên. | ...ランギアン山の三つの峰と西原のロンハウスの屋根の形を連想させます。 | `proper_noun_error` | Mount Langbiang is misspelled as 'ランギアン山' (Rangian) instead of 'ランビアン山' (Ranbian). | ...ランビアン山の三つの峰... |
| `zh` | 🟡 MEDIUM | `blocks[6]` | ...và dáng mái nhà rông Tây Nguyên. | ...以及西原地区 communal house 的屋顶造型。 | `untranslated_fragment` | Leftover English phrase 'communal house' inside Chinese text for 'nhà rông'. | ...以及西原地区公房（Rông屋）的屋顶造型。 |
| `de` | 🔵 LOW | `blocks[8]` | ...trải nghiệm du lịch đặc trưng của vùng đất ngàn hoa. | ...besonderes touristisches Erlebnisort der Region des tausend Blumen. | `grammar_error` | Incorrect genitive singular article 'des' with plural noun 'tausend Blumen' (should be 'der'). | ...der Region der tausend Blumen. |
