# Báo cáo Audit Đa ngôn ngữ: Dòng chảy thời gian - Di sản xưa và nay | Deep Culture

- **Route gốc**: `/dong-chay-thoi-gian`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/dong-chay-thoi-gian
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:38:22
- **Tổng số lỗi phát hiện**: `19`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 4 | 0 | 0 | **5** |
| **DE** (German (Deutsch)) | `/de/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 4 | 0 | 0 | **5** |
| **ES** (Spanish (Español)) | `/es/dong-chay-thoi-gian` | 🔴 CRITICAL | 1 | 4 | 0 | 0 | **5** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** Einsäulenpagode (Lien Hoa Dai) |
| **EN** | `/en/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** One Pillar Pagoda (Lien Hoa Dai) |
| **ES** | `/es/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** Pagoda del Pilar Único (Lien Hoa Dai) |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** Pagode au Pilier Unique (Lien Hoa Dai) |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** 一柱寺 (蓮花台) |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** 일주사 (연화대) |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Nội dung bị thay thế sai lệch hoàn toàn so với bản gốc. **→ Gợi ý:** 一柱寺 (莲花台) |
| **DE** | `/de/dong-chay-thoi-gian` | `block[11]` | 3 Tái hiện chuyển đổi | 3 Original-Rekonstruktion | 🟠 HIGH | `mistranslated` | Sai nghĩa. 'Tái hiện chuyển đổi' là sự so sánh xưa và nay, không phải 'tái hiện gốc'. **→ Gợi ý:** 3 Visualisierung des Wandels |
| **DE** | `/de/dong-chay-thoi-gian` | `block[12]` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | KI prognostiziert das vollständige historische Erscheinungsbild des Artefakts | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn, không còn ý nghĩa đối chiếu ảnh xưa và nay. **→ Gợi ý:** Verbinden Sie historische Archivfotos und aktuelle Ansichten zu einer nahtlosen Vergleichsperspektive. |
| **DE** | `/de/dong-chay-thoi-gian` | `block[1]` | DÒNG CHẢY THỜI GIAN | ERINNERUNGSRESTAURIERUNG | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' là 'Fluss der Zeit', không phải 'Erinnerungsrestaurierung'. **→ Gợi ý:** FLUSS DER ZEIT |
| **DE** | `/de/dong-chay-thoi-gian` | `block[2]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm nay. | KI rekonstruiert Artefakte und historische Ansichten auf Grundlage verlässlicher Geschichtsarchive. | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn sang mô tả về AI thay vì mô tả sự chuyển mình của di sản. **→ Gợi ý:** Entdecken Sie die Transformation des Kulturerbes anhand historischer Archivfotos und seines heutigen Erscheinungsbildes. |
| **ES** | `/es/dong-chay-thoi-gian` | `block[11]` | 3 Tái hiện chuyển đổi | 3 Reconstrucción original | 🟠 HIGH | `mistranslated` | Sai nghĩa. 'Tái hiện chuyển đổi' là sự so sánh xưa và nay, không phải 'tái hiện gốc'. **→ Gợi ý:** 3 Visualización de la transición |
| **ES** | `/es/dong-chay-thoi-gian` | `block[12]` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | La IA predice el aspecto histórico completo del artefacto | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn, không còn ý nghĩa đối chiếu ảnh xưa và nay. **→ Gợi ý:** Conecte las fotos de archivo antiguas y las vistas actuales para una perspectiva de comparación fluida. |
| **ES** | `/es/dong-chay-thoi-gian` | `block[1]` | DÒNG CHẢY THỜI GIAN | RESTAURACIÓN DE LA MEMORIA | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' là 'Flujo del tiempo', không phải 'Restauración de la memoria'. **→ Gợi ý:** FLUJO DEL TIEMPO |
| **ES** | `/es/dong-chay-thoi-gian` | `block[2]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm nay. | La IA reconstruye artefactos e imágenes patrimoniales basándose en archivos históricos fiables. | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn sang mô tả về AI thay vì mô tả sự chuyển mình của di sản. **→ Gợi ý:** Explore la transformación del patrimonio a través de las capas de fotografías de archivo antiguas y su aspecto actual. |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[11]` | 3 Tái hiện chuyển đổi | 3 Reconstitution d'origine | 🟠 HIGH | `mistranslated` | Sai nghĩa. 'Tái hiện chuyển đổi' là sự so sánh xưa và nay, không phải 'tái hiện gốc'. **→ Gợi ý:** 3 Visualisation de la transition |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[12]` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | L'IA prédit l'aspect historique complet de l'artefact | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn, không còn ý nghĩa đối chiếu ảnh xưa và nay. **→ Gợi ý:** Connectez les photos d'archives anciennes et les vues actuelles pour une comparaison fluide. |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[1]` | DÒNG CHẢY THỜI GIAN | RESTAURATION DE LA MÉMOIRE | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' là 'Flux du temps', không phải 'Restauration de la mémoire'. **→ Gợi ý:** FLUX DU TEMPS |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[2]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm nay. | L'IA reconstitue les artefacts et l'imagerie patrimoniale à partir d'archives historiques fiables. | 🟠 HIGH | `mistranslated` | Nội dung bị thay đổi hoàn toàn sang mô tả về AI thay vì mô tả sự chuyển mình của di sản. **→ Gợi ý:** Explorez la transformation du patrimoine à travers les couches d'archives photographiques anciennes et son aspect actuel. |
