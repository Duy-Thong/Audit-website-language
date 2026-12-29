# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/den-cho-cui`

- **Route:** `/van-hoa/ha-tinh/den-cho-cui`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/den-cho-cui
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__den-cho-cui.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/den-cho-cui | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/den-cho-cui | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/den-cho-cui | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/den-cho-cui | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[7]` | Đền Chợ Củi, còn gọi là Thánh Mẫu Linh Từ, trước hết là nơi thờ Thánh Mẫu... | 集市柴祠，又称圣母女祠，首先是供奉圣母的地方... | `wrong_proper_noun` | 'Thánh Mẫu Linh Từ' bị dịch sai thành '圣母女祠' (Nữ Từ) thay vì '圣母灵祠' (trong description và blocks[7]). **→ Gợi ý:** Sửa thành '圣母灵祠'. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | ...với hệ thống ban thờ Ngọc Hoàng, Thánh Mẫu, các Quan, Chầu, Hoàng, Cô, Cậu... | ...玉皇、聖母、各関、朝、皇、娘、坊の祭壇体系を有しています... | `wrong_cultural_term` | Dùng sai chữ Hán cho 'các Quan' ('各関' nghĩa là cửa ải, thay vì '官' hoặc phiên âm katakana). **→ Gợi ý:** Dùng phiên âm katakana hoặc chữ Hán phù hợp cho hệ thống Tứ Phủ (vd: 官, 朝, 皇, 姑, cậu). |
| `ja` | 🟡 MEDIUM | `headings[3]` | Dấu thiêng Quan Hoàng Mười giữa đất xứ Nghệ | ゲアの地におけるクアンホアンムオイの聖痕 | `wrong_proper_noun` | Địa danh 'xứ Nghệ' bị phiên âm thiếu/sai thành 'ゲア' (trong description, headings[3], blocks[4], [7], [13]). **→ Gợi ý:** Sửa thành 'ゲアン地方' hoặc 'ゲティン地方'. |
| `zh` | 🟡 MEDIUM | `headings[2]` | Đền Chợ Củi – tìm về chốn thiêng Quan Hoàng Mười bên sông Lam | 集市柴祠——寻访蓝江畔十皇子的神圣之地 | `wrong_cultural_term` | 'Quan Hoàng Mười' bị dịch thành '十皇子' (Thập Hoàng Tử) ở headings[2], [3] và blocks[4], [7], [8], [9], [13], không nhất quán với '十皇爷' ở bài khác. **→ Gợi ý:** Sửa thành '十皇爷' hoặc '黄十官'. |
| `de` | 🔵 LOW | `headings[4]` | Nép mình bên sông Lam, giữ nét cổ kính của một miền tín ngưỡng | Eingebettet am Ufer des Lam-Flusses, bewahrt es den alten Charme einer Glaubensregion | `grammar_error` | Dùng sai giống đại từ 'es' (trung tính) để chỉ 'der Chợ Củi-Tempel' (giống đực) ở headings[4] và blocks[10]. **→ Gợi ý:** Đổi 'bewahrt es' thành 'bewahrt er'. |
