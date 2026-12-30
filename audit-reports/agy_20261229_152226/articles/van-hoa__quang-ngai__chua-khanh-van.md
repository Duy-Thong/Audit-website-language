# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-khanh-van`

- **Route:** `/van-hoa/quang-ngai/chua-khanh-van`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-khanh-van
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-khanh-van.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-khanh-van | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-khanh-van | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-khanh-van | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-khanh-van | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-khanh-van | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-khanh-van | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-khanh-van | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[10]` | theo kiểu nhà rường ba gian hai chái | dans le style de maison sur pilotis à trois travées et deux ailes | `cultural_term_error` | 'Nhà rường' là kiến trúc nhà gỗ truyền thống có hệ rường cột, không phải 'maison sur pilotis' (nhà sàn). | dans le style de maison traditionnelle en bois (nhà rường) à trois travées et deux ailes |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Bửu Hoà / Chùa Bửu Châu / Chùa Thiên Ấn | Bửu Hoà寺 / Bửu Châu寺 / Thiên Ấn寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Kanji '寺' ở phần Địa điểm gần đây. | ブウホア寺 / ブウチャウ寺 / ティエンアン寺 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Bửu Hoà / Chùa Bửu Châu / Chùa Thiên Ấn | Bửu Hoà 사찰 / Bửu Châu 사찰 / Thiên Ấn 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Hangul '사찰' ở phần Địa điểm gần đây. | 부우호아 사찰 / 부우쩌우 사찰 / 티엔언 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Bửu Hoà / Chùa Bửu Châu / Chùa Thiên Ấn | Bửu Hoà寺 / Bửu Châu寺 / Thiên Ấn寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' ở phần Địa điểm gần đây. | 宝和寺 / 宝珠寺 / 天印寺 |
