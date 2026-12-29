# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua`

- **Route:** `/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks` | blocks[2]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 22) | blocks[4]: Tan Chau Silk - the glossy black hue from the Mac Nua fruit (length 23) | `ARRAY_MISMATCH` | blocks has 23 items vs 22 in vi due to an extra duplicated title block at blocks[4]. | Remove the duplicated title block at blocks[4]. |
| `en` | 🟡 MEDIUM | `headings` | headings[0]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 4) | headings[1]: Tan Chau Silk - the glossy black hue from the Mac Nua fruit (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because headings[1] duplicates the translated title already in headings[0]. | Remove the duplicated title at headings[1]. |
| `ko` | 🟡 MEDIUM | `blocks` | blocks[2]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 22) | blocks[4]: 떤쩌 비단 - 먹느어 열매에서 우러난 윤기 나는 검은 빛 (length 23) | `ARRAY_MISMATCH` | blocks has 23 items vs 22 in vi due to an extra duplicated title block at blocks[4]. | Remove the duplicated title block at blocks[4]. |
| `ko` | 🟡 MEDIUM | `headings` | headings[0]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 4) | headings[1]: 떤쩌 비단 - 먹느어 열매에서 우러난 윤기 나는 검은 빛 (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because headings[1] duplicates the title at headings[0]. | Remove the duplicated title at headings[1]. |
| `zh` | 🟡 MEDIUM | `blocks` | blocks[2]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 22) | blocks[4]: 新洲丝绸——来自乌木果的乌黑光泽 (length 23) | `ARRAY_MISMATCH` | blocks has 23 items vs 22 in vi due to an extra duplicated title block at blocks[4]. | Remove the duplicated title block at blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings` | headings[0]: Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa (length 4) | headings[1]: 新洲丝绸——来自乌木果的乌黑光泽 (length 5) | `ARRAY_MISMATCH` | headings has 5 items vs 4 in vi because headings[1] duplicates the title at headings[0]. | Remove the duplicated title at headings[1]. |
| `ko` | 🔵 LOW | `description, blocks` | Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa | 떤쩌 비단 - 먹느어 열매에서 우러난 윤기 나는 검은 빛 | `PLACE_NAME_ERROR` | Tân Châu is inconsistently transliterated as 떤쩌 in description/body vs 떤쩌우 in title/h1. | Standardize Tân Châu to 떤쩌우 throughout. |
