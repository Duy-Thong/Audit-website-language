# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-sac-tu-long-an`

- **Route:** `/van-hoa/dong-thap/chua-sac-tu-long-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-sac-tu-long-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-sac-tu-long-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-sac-tu-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-sac-tu-long-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-sac-tu-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-sac-tu-long-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-sac-tu-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-sac-tu-long-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-sac-tu-long-an | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[8]` | cùng một cấp bằng sắc tứ | 勅額の位牌を下賜しました | `mistranslation` | Dịch sai `bằng sắc tứ` (văn bằng sắc phong của vua) thành `位牌` (bài vị thờ cúng). **→ Gợi ý:** Sửa thành `勅賜の辞令書` hoặc `勅賜の免状`. |
| `ja` | 🟡 MEDIUM | `description` | kiến trúc gỗ căm xe đồ sộ | 堂々たるカム xe 材の木造建築 | `mixed_script` | Trộn Katakana (カム), chữ Latin (xe) và Kanji (材) trong tên loại gỗ. **→ Gợi ý:** Sửa thành `カムセ材` hoặc `カム・セ材`. |
| `de` | 🔵 LOW | `blocks[10]` | các bao lam, liễn đối, hoành phi và đại tự | die Bao Lam, Liễn Đối, Hoành Phi und Đại Tự | `untranslated_term` | Giữ nguyên 4 danh từ tiếng Việt giữa câu tiếng Đức mà không dịch nghĩa. **→ Gợi ý:** Dịch nghĩa các thuật ngữ kiến trúc như `Schnitzbögen, Spruchpaare, Horizontaltafeln und Großzeichen`. |
| `es` | 🔵 LOW | `blocks[10]` | các bao lam, liễn đối, hoành phi và đại tự | los bao lam, los liễn đối, los hoành phi y los đại tự | `untranslated_term` | Giữ nguyên 4 danh từ tiếng Việt giữa câu tiếng Tây Ban Nha mà không dịch nghĩa. **→ Gợi ý:** Dịch nghĩa như `dinteles tallados, pareados, paneles horizontales y grandes caracteres`. |
| `zh` | 🔵 LOW | `blocks[5], blocks[8]` | bên rạch Tràm | 在檳（Tràm）河畔 / 檳河畔 | `mistranslation` | Dịch nhầm `Tràm` (cây tràm) thành chữ Hán `檳` (cây cau/binh lang). **→ Gợi ý:** Phiên âm hoặc dịch đúng nghĩa cây tràm (ví dụ `梣河` hoặc `茶姆河`). |
