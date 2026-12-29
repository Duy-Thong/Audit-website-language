# Báo cáo Audit Đa ngôn ngữ: Deep Culture - Nền tảng Di sản Văn hóa Việt Nam

- **Route gốc**: `/`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:25:30
- **Tổng số lỗi phát hiện**: `25`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/` | 🔴 CRITICAL | 10 | 0 | 0 | 0 | **10** |
| **DE** (German (Deutsch)) | `/de/` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/` | 🔴 CRITICAL | 10 | 0 | 0 | 0 | **10** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/24 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **EN** | `/en/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/24 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch EN). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang English. |
| **ES** | `/es/` | `block[46]` | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha, vẫn giữ nguyên tiếng Việt. **→ Gợi ý:** Momentos de reunión: Cálidas reuniones familiares durante el Tet |
| **ES** | `/es/` | `block[47]` | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha, vẫn giữ nguyên tiếng Việt. **→ Gợi ý:** Abrazos apretados y sonrisas radiantes de los seres queridos al reencontrarse tras meses de distancia |
| **ES** | `/es/` | `block[64]` | Từ mái đình đến tình làng ở miền quê Bắc Bộ | Từ mái đình đến tình làng ở miền quê Bắc Bộ | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Desde el tejado de la casa comunal hasta el afecto pueblerino en la campiña del Norte |
| **ES** | `/es/` | `block[65]` | Bài viết của chuyên mục Kể chuyện Văn hoá | Bài viết của chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Artículo de la sección Relatos Culturales |
| **ES** | `/es/` | `block[66]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** La concepción de «Asentarse para prosperar» |
| **ES** | `/es/` | `block[67]` | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** A cada estación su alimento: Una dieta en armonía con el ritmo de la naturaleza |
| **ES** | `/es/` | `block[68]` | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** La costumbre de quemar papel votivo en la vida cultural vietnamita |
| **ES** | `/es/` | `block[69]` | Bài viết của Chuyên mục Kể chuyện Văn hoá | Bài viết của Chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Artículo de la sección Relatos Culturales |
| **ES** | `/es/` | `block[70]` | Phong tục cưới hỏi của người Việt | Phong tục cưới hỏi của người Việt | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Las costumbres de bodas del pueblo vietnamita |
| **ES** | `/es/` | `block[71]` | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Visitar templos a principios de año: Una hermosa tradición espiritual en la vida de los vietnamitas |
| **FR** | `/fr/` | `block[46]` | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp, vẫn còn nguyên văn bản gốc tiếng Việt. **→ Gợi ý:** Moments de retrouvailles : Chaleureuses réunions de famille pendant le Têt |
| **FR** | `/fr/` | `block[47]` | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp, vẫn còn nguyên văn bản gốc tiếng Việt. **→ Gợi ý:** Des câlins serrés et des sourires radieux entre proches après des mois de séparation |
| **FR** | `/fr/` | `block[64]` | Từ mái đình đến tình làng ở miền quê Bắc Bộ | Từ mái đình đến tình làng ở miền quê Bắc Bộ | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** Du toit de la communal house à l'amour villageois dans la campagne du Nord |
| **FR** | `/fr/` | `block[65]` | Bài viết của chuyên mục Kể chuyện Văn hoá | Bài viết của chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** Article de la rubrique Récits Culturels |
| **FR** | `/fr/` | `block[66]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** La conception de « S'installer pour prospérer » |
| **FR** | `/fr/` | `block[67]` | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời | Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** À chaque saison ses produits : Une alimentation en harmonie avec le rythme de la nature |
| **FR** | `/fr/` | `block[68]` | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam | Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** La coutume de brûler des offrandes votives en papier dans la vie culturelle vietnamienne |
| **FR** | `/fr/` | `block[69]` | Bài viết của Chuyên mục Kể chuyện Văn hoá | Bài viết của Chuyên mục Kể chuyện Văn hoá | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** Article de la rubrique Récits Culturels |
| **FR** | `/fr/` | `block[70]` | Phong tục cưới hỏi của người Việt | Phong tục cưới hỏi của người Việt | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** Les coutumes de mariage du peuple vietnamien |
| **FR** | `/fr/` | `block[71]` | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt | Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt | 🔴 CRITICAL | `untranslated` | Chưa được dịch sang tiếng Pháp **→ Gợi ý:** Faire des pèlerinages en début d'année : Une belle tradition spirituelle dans la vie des Vietnamiens |
| **JA** | `/ja/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch JA). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Japanese (日本語). |
| **KO** | `/ko/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch KO). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Korean (한국어). |
| **ZH** | `/zh/` | `full_article` | Khám phá chiều sâu văn hóa Việt | Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/20 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ZH). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Chinese Simplified (中文). |
