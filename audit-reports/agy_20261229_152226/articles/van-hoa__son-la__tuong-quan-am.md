# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/tuong-quan-am`

- **Route:** `/van-hoa/son-la/tuong-quan-am`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/tuong-quan-am
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__tuong-quan-am.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/tuong-quan-am | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/tuong-quan-am | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[4], blocks[5], blocks[10], blocks[11]` | người Thái / người Thái trắng | los tailandeses / los tailandeses blancos | `cultural_term` | Dịch sai dân tộc Thái ở Việt Nam thành 'los tailandeses' (người quốc tịch Thái Lan). | el pueblo thái / los thái blancos |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Tượng Quán Thế Âm Bồ Tát nằm trên đồi Pú Nghịu, thuộc xã Quỳnh Nhai, tỉnh Sơn La, trong Khu du lịch văn hóa tâm linh Quỳ | 观世音菩萨像位于山罗省琼崖乡Pú Nghịu山丘上，属于琼崖精神文化旅游区。琼崖的泰族人通常称其为南汉观音，因为雕像就位于南汉庙后方，处于一个与当地社区许多古老故事和信仰相关的空间中。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Nghịu山丘上，属于琼崖精神文化旅游区。琼崖的泰族人通常称其为南汉观音，因为雕像就位于南汉庙后方，处于一个与当地社区许多古老故事和信仰相关的空间中。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Tượng được đặt trên vị trí cao theo thế tựa sơn, hướng thủy, phía sau là dãy núi Kẻ Tạng, phía trước mở ra toàn cảnh lòn | 雕像被安置在背山面水的高处，后方是Kẻ Tạng山脉，前方展开山罗水电站湖的全景。从雕像脚下，游客可以俯瞰宽阔的湖面，以及群山、大小岛屿和沱江上的航线。这一位置使雕像成为参观琼崖精神旅游区时易于辨认的地标，同时也在佛教空间与湖区景观之间建立 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 雕像被安置在背山面水的高处，后方是Kẻ, Tạng山脉，前方展开山罗水电站湖的全景。从雕像脚下，游客可以俯瞰宽阔的湖面，以及群山、大小岛屿和沱江上的航线。这一位置使雕像成为参观琼崖精神旅游区时易于辨认的地标，同时也在佛教空间与湖区景观之间建立了联系。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
