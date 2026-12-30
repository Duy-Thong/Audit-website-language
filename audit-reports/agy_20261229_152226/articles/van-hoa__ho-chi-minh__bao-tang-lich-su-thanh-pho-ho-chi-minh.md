# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh`

- **Route:** `/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__bao-tang-lich-su-thanh-pho-ho-chi-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm tại số 2 Nguyễn Bỉnh Khiêm, phường Sài Gòn, Thành phố Hồ Chí Minh. | 호찌민시 사이공坊 Nguyễn Bỉnh Khiêm 2번지에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì dùng từ tiếng Hàn. | 호찌민시 사이공 동 Nguyễn Bỉnh Khiêm 2번지에 위치해 있습니다. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Không gian trưng bày của Bảo tàng Lịch sử Thành phố Hồ Chí Minh mở ra hành trình khám phá những dấu tích khảo cổ và hiện | 胡志明市历史博物馆的展示空间开启了探索东山、Óc Eo、占婆、高棉等多个文化考古遗迹和文物的旅程。国宝体系中的亮点包括Đồng Dương佛像、Devi女神和观音菩萨。通过每一件文物，游客可以更清晰地了解各个时期居民的生活、信仰、艺术和文化 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Eo、占婆、高棉等多个文化考古遗迹和文物的旅程。国宝体系中的亮点包括Đồng, Dương佛像、Devi女神和观音菩萨。通过每一件文物，游客可以更清晰地了解各个时期居民的生活、信仰、艺术和文化交流。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep Culture | 호찌민시 역사 박물관 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[7]` | công trình đã được công nhận là Di tích kiến trúc nghệ thuật cấp Quốc gia. | 2012年，该建筑被认定为国家級艺术建筑遗迹。 | `mixed_script` | Dùng chữ Hán Phồn thể '級' lẫn trong văn bản tiếng Trung Giản thể. | 2012年，该建筑被认定为国家级艺术建筑遗迹。 |
