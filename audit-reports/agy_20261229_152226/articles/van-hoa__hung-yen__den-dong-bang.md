# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/den-dong-bang`

- **Route:** `/van-hoa/hung-yen/den-dong-bang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/den-dong-bang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__den-dong-bang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/den-dong-bang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/den-dong-bang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/den-dong-bang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/den-dong-bang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/den-dong-bang | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[7]` | thực hành nghi lễ hầu đồng | ホンダオ儀式 | `cultural_term_mistranslation` | 'hầu đồng' is mis-transliterated as 'ホンダオ' (hon dao) instead of 'ハウドン'. | ハウドン儀式 |
| `ja` | 🟡 MEDIUM | `blocks[7]` | hàng vạn thanh đồng, đạo quan | 何万人ものタイン・ドン、道観 | `cultural_term_mistranslation` | 'đạo quan' (道官, ritual master/priest) is mistranslated as '道観' (a Taoist temple building). | タイン・ドン、道官（儀礼師） |
| `ja` | 🟡 MEDIUM | `title` | Đền Đồng Bằng - Hưng Yên \| Deep Culture | ドンベン寺 - フンイエン省 \| Deep Culture | `place_name_mistranslation` | 'Đồng Bằng' is mis-transliterated as 'ドンベン' (Dong Ben) instead of 'ドンバン' (Dong Bang) across title, h1, headings[0], and blocks. | ドンバン寺 |
| `ko` | 🟡 MEDIUM | `description` | các quan lớn thuộc Thoải Phủ | 탈부에 속한 대관들을 | `cultural_term_mistranslation` | 'Thoải Phủ' (Water Palace, 수부/토아이부) is mistranslated/corrupted as meaningless '탈부'. | 토아이부(水府)에 속한 대관들을 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | hàng vạn thanh đồng, đạo quan | 成千上万的童身、道观 | `cultural_term_mistranslation` | 'đạo quan' (道官, ritual master/priest) is mistranslated as '道观' (a Taoist temple building). | 童身、道官 |
| `es` | 🔵 LOW | `blocks[6]` | hoành phi, cửa võng | tablillas y cortinas de puertas | `cultural_term_mistranslation` | 'cửa võng' is a carved wooden archway/valance, not 'door curtains' (cortinas de puertas). | arcos de madera tallados (cửa võng) |
| `ko` | 🔵 LOW | `blocks[6]` | hoành phi, cửa võng | 횡편, 문 커튼 시스템은 | `cultural_term_mistranslation` | 'cửa võng' is a traditional carved wooden temple archway/valance, not a 'door curtain' (문 커튼). | 투각 목조 아치(끄어봉) |
