# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac`

- **Route:** `/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[10], blocks[13]` | làng Quậy | クアン村 | `mistranslation_proper_noun` | Phiên âm sai tên địa danh 'làng Quậy' thành 'クアン村' (Quang/Quan). | クアイ村 |
| `zh` | 🟠 HIGH | `blocks[15]` | tuồng, chèo, múa rối nước và hát quan họ | 嘲剧、嘲歌、水上木偶和官贺等传统艺术形式 | `mistranslation_cultural_term` | Dịch sai thuật ngữ nghệ thuật truyền thống: 'tuồng' bị dịch thành '嘲剧' (Chèo), còn 'chèo' bị dịch thành '嘲歌'. | 丛剧、嘲剧、水上木偶和官贺 |
| `zh` | 🟠 HIGH | `blocks[20]` | biểu diễn tuồng, chèo, múa rối nước, hát quan họ. | 以及tuồng、chèo、水上木偶、quan họ歌唱表演。 | `untranslated_fragment` | Sót các từ tiếng Việt có dấu ('tuồng', 'chèo', 'quan họ') chưa dịch ngay trong câu tiếng Trung. | 以及丛剧、嘲剧、水上木偶、官贺歌唱表演。 |
| `ko` | 🟡 MEDIUM | `blocks[16]` | và hát quan họ | 관호 singing과 같은 전통 예술 공연도 | `untranslated_fragment` | Sót từ tiếng Anh 'singing' giữa câu tiếng Hàn. | 관호 노래 |
| `zh` | 🔵 LOW | `headings, blocks` | Lễ hội Cổ Loa - Dấu ấn lịch sử và tín ngưỡng trên đất kinh đô Âu Lạc | 古螺节——瓯雒国都故地上的历史与信仰印记 | `array_mismatch` | Lệch số phần tử (headings 4 vs 5, blocks 22 vs 23) do bản gốc vi bị lặp tiêu đề ở headings[1] và blocks[4], còn bản zh không lặp. | Đồng bộ lại cấu trúc tiêu đề giữa bản gốc vi và các bản dịch. |
