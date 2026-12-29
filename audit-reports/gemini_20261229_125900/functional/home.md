# Báo cáo Audit Đa ngôn ngữ: Deep Culture - Nền tảng Di sản Văn hóa Việt Nam

- **Route gốc**: `/`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:00:54
- **Tổng số lỗi phát hiện**: `13`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/` | 🔴 CRITICAL | 4 | 0 | 0 | 0 | **4** |
| **DE** (German (Deutsch)) | `/de/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/` | 🔴 CRITICAL | 4 | 0 | 0 | 0 | **4** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/24 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **EN** | `/en/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/24 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch EN). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang English. |
| **ES** | `/es/` | `block[46]` | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Momento de reunión: cálido encuentro familiar en el día del Tet |
| **ES** | `/es/` | `block[47]` | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Abrazos apretados y sonrisas radiantes de los seres queridos al reencontrarse tras meses de separación |
| **ES** | `/es/` | `block[65]` | Bài viết của chuyên mục Kể chuyện Văn hoá | Bài viết của chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Artículo de la sección de Relatos Culturales |
| **ES** | `/es/` | `block[68]` | Bài viết của Chuyên mục Kể chuyện Văn hoá | Bài viết của Chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Artículo de la sección de Relatos Culturales |
| **FR** | `/fr/` | `block[46]` | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Moments de retrouvailles : Réunion de famille chaleureuse le jour du Têt |
| **FR** | `/fr/` | `block[47]` | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Des câlins serrés et des sourires éclatants de proches qui se retrouvent après des mois de séparation |
| **FR** | `/fr/` | `block[65]` | Bài viết của chuyên mục Kể chuyện Văn hoá | Bài viết của chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Article de la rubrique Récits Culturels |
| **FR** | `/fr/` | `block[68]` | Bài viết của Chuyên mục Kể chuyện Văn hoá | Bài viết của Chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Nội dung tiếng Việt chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Article de la rubrique Récits Culturels |
| **JA** | `/ja/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch JA). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Japanese (日本語). |
| **KO** | `/ko/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch KO). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Korean (한국어). |
| **ZH** | `/zh/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/20 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ZH). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Chinese Simplified (中文). |
