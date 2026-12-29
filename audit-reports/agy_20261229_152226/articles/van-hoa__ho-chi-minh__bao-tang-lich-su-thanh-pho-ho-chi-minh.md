# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh`

- **Route:** `/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__bao-tang-lich-su-thanh-pho-ho-chi-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Lăng Ông Bà Chiểu | Lang Ong Ba Chieu Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Lăng Ông Bà Chiểu' \| Thực tế='Lang Ong Ba Chieu Temple' \| Chuẩn H1='Tomb of Le Van Duyet (Lang Ong Ba Chieu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Dinh Độc Lập | 統一会堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='統一会堂' \| Chuẩn H1='独立宮殿' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Lăng Ông Bà Chiểu | オンバーチウ廟 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Lăng Ông Bà Chiểu' \| Thực tế='オンバーチウ廟' \| Chuẩn H1='ラン・オン・バー・チエウ' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Bảo tàng Chứng tích Chiến tranh | 전쟁 증적 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Chứng tích Chiến tranh' \| Thực tế='전쟁 증적 박물관' \| Chuẩn H1='전쟁 증거 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Dinh Độc Lập | 통일궁 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='통일궁' \| Chuẩn H1='독립궁' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm tại số 2 Nguyễn Bỉnh Khiêm, phường Sài Gòn, Thành phố Hồ Chí Minh. | 호찌민시 사이공坊 Nguyễn Bỉnh Khiêm 2번지에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì dùng từ tiếng Hàn. | 호찌민시 사이공 동 Nguyễn Bỉnh Khiêm 2번지에 위치해 있습니다. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[15]` | Lăng Ông Bà Chiểu | 바찌에우 사당 | `mistranslation` | Dịch thiếu 'Ông' (Lê Văn Duyệt), biến tên di tích thành 'Đền Bà Chiểu' dễ gây nhầm lẫn nhân vật lịch sử được thờ. | 랑옹바찌에우 (레반주옛 묘) |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Dinh Độc Lập | 统一宫 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Dinh Độc Lập' \| Thực tế='统一宫' \| Chuẩn H1='独立宫' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Lăng Ông Bà Chiểu | 巴沼翁陵 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Lăng Ông Bà Chiểu' \| Thực tế='巴沼翁陵' \| Chuẩn H1='婆沼翁陵' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Không gian trưng bày của Bảo tàng Lịch sử Thành phố Hồ Chí Minh mở ra hành trình khám phá những dấu tích khảo cổ và hiện | 胡志明市历史博物馆的展示空间开启了探索东山、Óc Eo、占婆、高棉等多个文化考古遗迹和文物的旅程。国宝体系中的亮点包括Đồng Dương佛像、Devi女神和观音菩萨。通过每一件文物，游客可以更清晰地了解各个时期居民的生活、信仰、艺术和文化 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Eo、占婆、高棉等多个文化考古遗迹和文物的旅程。国宝体系中的亮点包括Đồng, Dương佛像、Devi女神和观音菩萨。通过每一件文物，游客可以更清晰地了解各个时期居民的生活、信仰、艺术和文化交流。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Lịch sử Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep Culture | 호찌민시 역사 박물관 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[7]` | công trình đã được công nhận là Di tích kiến trúc nghệ thuật cấp Quốc gia. | 2012年，该建筑被认定为国家級艺术建筑遗迹。 | `mixed_script` | Dùng chữ Hán Phồn thể '級' lẫn trong văn bản tiếng Trung Giản thể. | 2012年，该建筑被认定为国家级艺术建筑遗迹。 |
