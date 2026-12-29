# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la`

- **Route:** `/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks` | blocks[2]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 21) | blocks[2]: untranslated vi h1; blocks[4]: Lúng Ta - The hair-washing festival... (length 22) | `ARRAY_MISMATCH` | blocks has 22 items vs 21 in vi because blocks[2] is untranslated vi h1 and blocks[4] adds the translated title. | Put the translated title at blocks[2] and remove blocks[4]. |
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 4) | headings[0]: untranslated vi h1; headings[1]: Lúng Ta - The hair-washing festival... (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because untranslated h1 is kept at [0] and translated title is added at [1]. | Replace headings[0] with the translated title and remove the duplicate. |
| `ja` | 🟡 MEDIUM | `blocks` | blocks[2]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 21) | blocks[2]: untranslated vi h1; blocks[4]: ルンタ - ソンラ省クインニャイの白タイ族... (length 22) | `ARRAY_MISMATCH` | blocks has 22 items vs 21 in vi because blocks[2] is untranslated vi h1 and blocks[4] adds the translated title. | Put the translated title at blocks[2] and remove blocks[4]. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | Giữa nhịp sống hiện đại, Lúng Ta vẫn được gìn giữ... cách người Thái Trắng nhắc nhớ về cội nguồn | 現代の生活のリズムの中で、Lúng Taは今なお... タイ・チャン族が自らのルーツを思い起こし | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Lúng Ta' (elsewhere ルンタ) and literal 'タイ・チャン族' for Thái Trắng (elsewhere 白タイ族). | Use ルンタ and 白タイ族 consistently. |
| `ja` | 🟡 MEDIUM | `headings` | headings[0]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 4) | headings[0]: untranslated vi h1; headings[1]: ルンタ - ソンラ省クインニャイの白タイ族... (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because untranslated h1 is kept at [0] and translated title is added at [1]. | Replace headings[0] with the translated title and remove the duplicate. |
| `ko` | 🟡 MEDIUM | `blocks` | blocks[2]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 21) | blocks[2]: untranslated vi h1; blocks[4]: 룽따 - 꾸인나이, 선라의 타이짱족... (length 22) | `ARRAY_MISMATCH` | blocks has 22 items vs 21 in vi because blocks[2] is untranslated vi h1 and blocks[4] adds the translated title. | Put the translated title at blocks[2] and remove blocks[4]. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Giữa nhịp sống hiện đại, Lúng Ta vẫn được gìn giữ... cách người Thái Trắng nhắc nhớ về cội nguồn | 현대 생활의 흐름 속에서도 Lúng Ta는... Thái Trắng 사람들이 뿌리를 기억하고 | `LEFTOVER_VIETNAMESE` | Leftover Vietnamese 'Lúng Ta' and 'Thái Trắng' in Korean sentence (elsewhere 룽따 and 타이짱족). | Use 룽따 and 타이짱족 consistently. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 4) | headings[0]: untranslated vi h1; headings[1]: 룽따 - 꾸인나이, 선라의 타이짱족... (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because untranslated h1 is kept at [0] and translated title is added at [1]. | Replace headings[0] with the translated title and remove the duplicate. |
| `zh` | 🟡 MEDIUM | `blocks` | blocks[2]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 21) | blocks[2]: untranslated vi h1; blocks[4]: Lúng Ta——山罗省琼崖白泰人... (length 22) | `ARRAY_MISMATCH` | blocks has 22 items vs 21 in vi because blocks[2] is untranslated vi h1 and blocks[4] adds the translated title. | Put the translated title at blocks[2] and remove blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lúng Ta - Lễ hội gội đầu tiễn năm cũ... (length 4) | headings[0]: untranslated vi h1; headings[1]: Lúng Ta——山罗省琼崖白泰人... (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because untranslated h1 is kept at [0] and translated title is added at [1]. | Replace headings[0] with the translated title and remove the duplicate. |
