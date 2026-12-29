# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh`

- **Route:** `/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[13]` | trung tâm thờ tự lớn trong tín ngưỡng Đạo Mẫu | 송 사당을 도교 성모 신앙의 대표적 제사 중심지로 만들었다 | `mistranslation` | Dịch nhầm 'Đạo Mẫu' (tín ngưỡng thờ Mẫu bản địa Việt Nam) thành '도교' (Đạo giáo). | Sửa '도교 성모 신앙' thành '베트남 모신 신앙(Đạo Mẫu)'. |
| `zh` | 🔵 LOW | `blocks[5]` | Lễ hội Sòng Sơn - Ba Dội | 岑山—巴堆庙会 | `inconsistency` | Dịch tên 'Sòng Sơn - Ba Dội' không nhất quán: title/h1/blocks[17-19] dùng '宋山-三堆', còn description/blocks[4-16] dùng '岑山—巴堆'. | Thống nhất dùng '宋山—三堆' (hoặc '宋山—巴堆') xuyên suốt bài. |
