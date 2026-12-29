# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam`

- **Route:** `/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[16]` | Tượng đài Quốc công Tiết chế Hưng Đạo Đại Vương Trần Quốc Tuấn | 国 công 節制興道大王チャン・クオック・トゥアンの記念像 | `mixed_script_untranslated` | Sót chữ tiếng Việt 'công' lẫn giữa cụm Hán tự '国 công 節制' trong bản tiếng Nhật. **→ Gợi ý:** Sửa '国 công 節制' thành '国公節制'. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | trộn kỹ với trấu và giấy dó | 与稻壳和竹纸仔细混合 | `wrong_cultural_term` | Dịch 'giấy dó' thành '竹纸' (giấy tre), sai chất liệu truyền thống của giấy dó (làm từ vỏ cây dó). **→ Gợi ý:** Sửa '竹纸' thành '构皮纸' hoặc 'dó纸'. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | hiện tọa lạc tại xã Ý Yên, tỉnh Ninh Bình | 现位于宁平省意安县 | `mistranslation` | Dịch 'xã Ý Yên' thành '意安县' (huyện Ý Yên), sai cấp hành chính sau sáp nhập 2025 và mâu thuẫn với '意安乡' ở blocks[18]. **→ Gợi ý:** Sửa '意安县' thành '意安乡'. |
