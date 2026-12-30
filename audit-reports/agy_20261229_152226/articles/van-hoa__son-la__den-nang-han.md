# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/den-nang-han`

- **Route:** `/van-hoa/son-la/den-nang-han`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/den-nang-han
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__den-nang-han.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-nang-han | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/den-nang-han | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/den-nang-han | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/den-nang-han | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-nang-han | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/den-nang-han | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/den-nang-han | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `description, blocks[5], blocks[11]` | xã Quỳnh Nhai | 꾸인짜이현 | `mistranslation` | Administrative unit 'xã' (commune) mistranslated as '현' (district/huyện). | 꾸인냐이 면 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | múa xòe ... đàn tính | 跳 xòe 舞 ... đàn tính | `untranslated` | Vietnamese terms with diacritics ('xòe', 'đàn tính') left untranslated in Chinese sentence. | 跳摆手舞 ... 天琴 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Trong nghi lễ, người dân dâng lễ tại miếu Nàng Han, thực hiện các nghi thức cầu an, múa xòe rồi xuống bến sông gội đầu. | 仪式中，民众在娘汉庙献祭，进行祈福仪式、跳 xòe 舞，然后下到河埠洗头。节庆空间还有鼓、锣、đàn tính、抛绣球以及泰族各种社区活动形式。2026年，娘汉庙继续作为琼崖乡文化、体育和旅游周的上香地点，表明娘汉传说仍然存在于社区的当代文 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 舞，然后下到河埠洗头。节庆空间还有鼓、锣、đàn | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Không gian thờ Nàng Han ban đầu nằm tại bản Mường Chiên, nhưng sau khi xây dựng thủy điện Sơn La, khu vực này nằm trong | 娘汉的祭祀空间最初位于孟占村，但在山罗水电站建成后，该区域位于库区范围内。在琼崖心灵文化旅游区形成过程中，庙宇被迁移并重建于Pú Nghịu山丘上。现有建筑群规模近14公顷，三面朝向沱江；与灵山寺一起，还有观世音菩萨像及寺庙、佛塔等建筑。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Nghịu山丘上。现有建筑群规模近14公顷，三面朝向沱江；与灵山寺一起，还有观世音菩萨像及寺庙、佛塔等建筑。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
