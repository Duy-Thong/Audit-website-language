# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-phuc-chi`

- **Route:** `/van-hoa/ninh-binh/chua-phuc-chi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-phuc-chi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-phuc-chi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-phuc-chi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-phuc-chi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-phuc-chi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-phuc-chi | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-phuc-chi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-phuc-chi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-phuc-chi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[4]` | khu vực Phúc Chỉ cùng Tân Thịnh được tổ chức thành thôn Yên Thắng. | 福址地区与新春被组织为安胜村。 | `wrong_place_name` | Place name 'Tân Thịnh' (新盛) was mistranslated as '新春' (Tân Xuân). | 福址地区与新盛被组织为安胜村。 |
| `zh` | 🟠 HIGH | `blocks[6]` | Phía trước là cánh đồng, phía sau hướng về khu vực núi Gôi. | 前面是田野，后面朝向伞山地区。 | `wrong_place_name` | 'núi Gôi' was mistranslated as '伞山' (Mount Tản), a completely different mountain. | 前面是田野，后面朝向Gôi山地区。 |
| `de` | 🟡 MEDIUM | `blocks[9]` | tổ chức Việt Nam Thanh niên Cách mạng Đồng chí Hội; ... Chi bộ Đông Dương Cộng sản Đảng | Organisation der Việt Nam Thanh niên Cách mạng Đồng chí Hội ... Zelle der Đông Dương Cộng sản Đảng | `untranslated_fragment` | Vietnamese historical organization names were left untranslated inside the German sentence. | Translate to 'Vereinigung der Revolutionären Jugend Vietnams' and 'Indochinesischen Kommunistischen Partei'. |
| `en` | 🟡 MEDIUM | `blocks[7]` | các cấu kiện bằng gỗ lim và mái lợp ngói nam. | ironwood components and roofs covered with male tiles. | `wrong_cultural_term` | 'ngói nam' (traditional southern terracotta tiles) was mistranslated as 'male tiles' (confusing nam=south with nam=male). | ironwood components and roofs covered with traditional southern tiles (ngói nam). |
| `ko` | 🔵 LOW | `blocks[7]` | các cấu kiện bằng gỗ lim và mái lợp ngói nam. | 자단나무 부재와 남쪽 기와로 덮인 지붕이 있다. | `mistranslation` | 'gỗ lim' (ironwood) was mistranslated as '자단나무' (red sandalwood/rosewood). | 철목(림나무) 부재와 남쪽 기와로 덮인 지붕이 있다. |
