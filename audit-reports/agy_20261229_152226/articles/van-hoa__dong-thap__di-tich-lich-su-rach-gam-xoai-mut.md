# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut`

- **Route:** `/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__di-tich-lich-su-rach-gam-xoai-mut.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `description` | người anh hùng áo vải Nguyễn Huệ | the hero in cloth armor Nguyen Hue | `mistranslation` | Dịch `áo vải` (áo vải bình dân) thành `cloth armor` (áo giáp bằng vải), sai nghĩa lịch sử/văn hóa. **→ Gợi ý:** Sửa thành `the peasant-clad hero` hoặc `the plain-clothed hero`. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | 48 cột gỗ căm xe | 48本のカム xe 木材の柱 | `mixed_script` | Trộn Katakana (カム), chữ Latin (xe) và Kanji (木材), để sót chữ `xe` chưa phiên âm. **→ Gợi ý:** Sửa thành `48本のカムセ材の柱`. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | 48 cột gỗ căm xe | 48개의 검은 목재 기둥 | `mistranslation` | Dịch sai `gỗ căm xe` thành `검은 목재` (gỗ đen/gỗ mun), sai tên loại gỗ. **→ Gợi ý:** Sửa thành `48개의 깜쎄 목재 기둥`. |
| `es` | 🔵 LOW | `blocks[11]` | mái lợp ngói âm dương | techo de tejas âm dương | `untranslated_term` | Để sót từ tiếng Việt `âm dương` chưa dịch trong tiếng Tây Ban Nha. **→ Gợi ý:** Sửa thành `techo de tejas yin-yang`. |
