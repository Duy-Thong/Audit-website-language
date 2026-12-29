# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac`

- **Route:** `/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__khu-di-tich-chien-thang-ap-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[8]` | phong trào “Thi đua Ấp Bắc, giết giặc lập công” | “ thi đua Ấp Bắc，杀敌立功”运动 | `untranslated_term` | Để sót cụm tiếng Việt `thi đua Ấp Bắc` giữa câu tiếng Trung kèm khoảng trắng thừa. **→ Gợi ý:** Sửa thành `“学习Ấp Bắc，杀敌立功”竞赛运动`. |
| `ja` | 🔵 LOW | `headings[3], blocks[6], blocks[7]` | Khoảng 200 tay súng | 約200人の銃士 | `mistranslation` | Dùng từ `銃士` (ngự lâm quân/musketeer) để dịch `tay súng` trong bối cảnh chiến tranh 1963. **→ Gợi ý:** Sửa thành `約200人の兵士` hoặc `約200人の戦闘員`. |
