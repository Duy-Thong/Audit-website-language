# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao`

- **Route:** `/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__mi-quang-hon-dat-xu-quang-tren-soi-mi-gao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5], blocks[16]` | mùi thơm của dầu phộng khử nén... củ nén giã dập vừa ngả vàng | レモングラスで香りづけしたピーナッツ油... 潰したレモングラスの根がほんのり色づくと | `MISTRANSLATION` | củ nén (nén shallots / Allium chinense) is mistranslated as レモングラス (lemongrass). | Replace レモングラス with エシャロット or 小ネギの根元(củ nén). |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Với nhiều phụ nữ Phú Chiêm... Tri thức dân gian Mỳ Quảng, tỉnh Quảng Nam | 多くのPhú Chiêmの女性にとって... クアンナム省のMỳ Quảngに関する民間知識 | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Phú Chiêm' and 'Mỳ Quảng' inside Japanese sentences (elsewhere フーチエム, ミークアン). | Use フーチエム and ミークアン consistently. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Với nhiều phụ nữ Phú Chiêm, gánh mì... nấu riêu cua | 많은 Phú Chiêm의 여성들에게 미(麵) 장사는... 꽃게 리에우를 끓이는 비법은 | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Phú Chiêm' (elsewhere 푸찌엠), Hanja (麵) mixed in Korean, and cua đồng (field crab) mistranslated as 꽃게 (sea crab). | Use 푸찌엠, remove Hanja (麵), and replace 꽃게 with 논게. |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[11], blocks[14], blocks[17]` | miếng bánh tráng nướng giòn tan... Bánh chín, từng lá mì được nhấc ra | 바삭하게 구운 반짝 한 조각... 반짝이 익으면 미 잎을 하나씩 들어내어 | `MISTRANSLATION` | bánh tráng (rice paper) is mistransliterated as 반짝 (Korean for 'sparkle'), and also used for steamed noodle sheet. | Use 반짱(라이스페이퍼) for bánh tráng and 반죽(면피) for bánh chín in blocks[14]. |
| `zh` | 🟡 MEDIUM | `blocks` | vi blocks ends at blocks[21] (length 22) | zh blocks splits paragraphs, adds 图1-图7 prefixes, and adds extra blocks[29]-[30] (length 31) | `ARRAY_MISMATCH` | zh blocks has 31 items vs 22 in vi due to splitting paragraphs (vi[8],[15],[17],[19],[21]) and adding 2 extra trailing blocks[29]-[30] not in vi. | Align paragraph structure with vi and remove the 2 extra trailing blocks not in the source. |
| `zh` | 🟡 MEDIUM | `blocks[28]-[30]` | tỉnh Quảng Nam... Tinh hoa mì Quảng - Phú Chiêm | 将 Quảng Nam省Mỳ Quảng民间知识... Mỳ Quảng精华 - Phú Chiêm... Quảng地的厨房里 | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Quảng Nam', 'Mỳ Quảng', 'Phú Chiêm', 'Quảng' inside Chinese sentences (elsewhere 广南, 广南面, 富占). | Translate consistently as 广南, 广南面, 富占. |
