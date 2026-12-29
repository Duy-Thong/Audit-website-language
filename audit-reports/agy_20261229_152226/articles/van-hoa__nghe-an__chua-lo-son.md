# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-lo-son`

- **Route:** `/van-hoa/nghe-an/chua-lo-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-lo-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-lo-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-lo-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-lo-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-lo-son | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-lo-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-lo-son | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-lo-son | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-lo-son | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `description` | Chùa Lô Sơn là ngôi chùa cổ linh thiêng tại thị xã Cửa Lò | Le pagode Lô Sơn est un ancien pagode sacré situé dans la ville de Cửa Lò | `grammar` | Sai giống ngữ pháp tiếng Pháp: 'pagode' là danh từ giống cái nhưng bị dùng giống đực xuyên suốt bài (le/du/un ancien). | Sửa 'Le pagode / un ancien pagode / du pagode' thành 'La pagode / une ancienne pagode / de la pagode' toàn bài. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | cây đại hơn 420 năm tuổi, cây mít hơn 360 năm tuổi và cây nhãn hơn 260 năm tuổi | 수령 420년 이상의 대수, 360년 이상의 미수, 260년 이상의 용안수가 있어 | `mistranslation` | 'cây mít' bị ghép âm Hán-Hàn vô nghĩa thành '미수'. | Sửa '미수' thành '잭프루트 나무'. |
| `de` | 🔵 LOW | `blocks[13]` | cây đại hơn 420 năm tuổi | ein über 420 Jahre alter đại-Baum | `untranslated_word` | Để sót từ tiếng Việt 'đại' giữa câu tiếng Đức. | Sửa 'đại-Baum' thành 'Frangipani-Baum'. |
| `en` | 🔵 LOW | `blocks[13]` | cây đại hơn 420 năm tuổi | note a đại tree over 420 years old | `untranslated_word` | Để sót từ tiếng Việt 'đại' (hoa đại/frangipani) giữa câu tiếng Anh. | Sửa 'đại tree' thành 'frangipani tree'. |
| `es` | 🔵 LOW | `blocks[13]` | cây đại hơn 420 năm tuổi | registran un árbol đại de más de 420 años | `untranslated_word` | Để sót từ tiếng Việt 'đại' giữa câu tiếng Tây Ban Nha. | Sửa 'un árbol đại' thành 'un árbol de frangipani'. |
| `fr` | 🔵 LOW | `blocks[13]` | cây đại hơn 420 năm tuổi | mentionnent un arbre đại de plus de 420 ans | `untranslated_word` | Để sót từ tiếng Việt 'đại' giữa câu tiếng Pháp. | Sửa 'un arbre đại' thành 'un frangipanier'. |
