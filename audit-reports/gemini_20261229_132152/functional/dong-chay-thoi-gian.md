# Báo cáo Audit Đa ngôn ngữ: Dòng chảy thời gian - Di sản xưa và nay | Deep Culture

- **Route gốc**: `/dong-chay-thoi-gian`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/dong-chay-thoi-gian
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:25:16
- **Tổng số lỗi phát hiện**: `42`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 2 | 0 | 0 | **5** |
| **JA** (Japanese (日本語)) | `/ja/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 2 | 0 | 0 | **5** |
| **KO** (Korean (한국어)) | `/ko/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 2 | 0 | 0 | **5** |
| **ZH** (Chinese Simplified (中文)) | `/zh/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 2 | 0 | 0 | **5** |
| **FR** (French (Français)) | `/fr/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 5 | 0 | 0 | **8** |
| **DE** (German (Deutsch)) | `/de/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 4 | 0 | 0 | **7** |
| **ES** (Spanish (Español)) | `/es/dong-chay-thoi-gian` | 🔴 CRITICAL | 3 | 4 | 0 | 0 | **7** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Verwechselt mit der Trường-Tiền-Brücke. **→ Gợi ý:** Thiên-Mụ-Pagode (Linh-Mụ-Pagode) |
| **DE** | `/de/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Verwechselt mit der Thiên-Mụ-Pagode. **→ Gợi ý:** Trường-Tiền-Brücke (Tràng-Tiền-Brücke) |
| **DE** | `/de/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Einsäulige Pagode fehlt und wurde durch Long-Biên-Brücke ersetzt. **→ Gợi ý:** Einsäulige Pagode (Liên Hoa Đài) |
| **EN** | `/en/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Nhầm lẫn nội dung với block Cầu Trường Tiền. **→ Gợi ý:** Thien Mu Pagoda (Linh Mu Pagoda) |
| **EN** | `/en/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Nhầm lẫn nội dung với block Chùa Thiên Mụ. **→ Gợi ý:** Truong Tien Bridge (Trang Tien Bridge) |
| **EN** | `/en/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Dịch sai và mất địa danh Chùa Một Cột thành Cầu Long Biên. **→ Gợi ý:** One Pillar Pagoda (Lien Hoa Dai) |
| **ES** | `/es/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Confundido con el puente Trường Tiền. **→ Gợi ý:** Pagoda Thiên Mụ (pagoda Linh Mụ) |
| **ES** | `/es/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Confundido con la pagoda Thiên Mụ. **→ Gợi ý:** Puente Trường Tiền (puente Tràng Tiền) |
| **ES** | `/es/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Falta la Pagoda del Pilar Único y se reemplazó. **→ Gợi ý:** Pagoda del Pilar Único (Liên Hoa Đài) |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Inversé avec le pont Trường Tiền. **→ Gợi ý:** Pagode Thiên Mụ (pagode Linh Mụ) |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Inversé avec la pagode Thiên Mụ. **→ Gợi ý:** Pont Trường Tiền (pont Tràng Tiền) |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Contenu de la pagode Một Cột manquant et remplacé. **→ Gợi ý:** Pagode au Pilier Unique (Liên Hoa Đài) |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Nhầm nội dung thành cầu Trường Tiền. **→ Gợi ý:** Thien Mu寺（Linh Mu寺） |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Nhầm nội dung thành chùa Thiên Mụ. **→ Gợi ý:** Truong Tien橋（Trang Tien橋） |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Mất địa danh Chùa Một Cột, dịch thành cầu Long Biên. **→ Gợi ý:** 一柱寺（蓮花台） |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | Nhầm lẫn với cầu Trường Tiền. **→ Gợi ý:** 티엔무 사원 (린무 사원) |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | Nhầm lẫn với chùa Thiên Mụ. **→ Gợi ý:** 쯔엉띠엔 다리 (짱띠엔 다리) |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | Mất tích nội dung Chùa Một Cột, thay bằng cầu Long Biên. **→ Gợi ý:** 못꼿 사원 (연화대) |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[33]` | Chùa Thiên Mụ (chùa Linh Mụ) | Cầu Trường Tiền (cầu Tràng Tiền) | 🔴 CRITICAL | `mistranslated` | 错译为场钱桥。 **→ Gợi ý:** 天姥寺（灵姥寺） |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[34]` | Cầu Trường Tiền (cầu Tràng Tiền) | Chùa Thiên Mụ (chùa Linh Mụ) | 🔴 CRITICAL | `mistranslated` | 错译为天姥寺。 **→ Gợi ý:** 场钱桥（长钱桥） |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[38]` | Chùa Một Cột (Liên Hoa Đài) | Cầu Long Biên | 🔴 CRITICAL | `missing_content` | 漏掉独柱寺并错译为龙编桥。 **→ Gợi ý:** 一柱寺（莲花台） |
| **DE** | `/de/dong-chay-thoi-gian` | `block[1]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm nay. | KI rekonstruiert Artefakte und historische Ansichten auf Grundlage verlässlicher Geschichtsarchive. | 🟠 HIGH | `mistranslated` | Nội dung bị lệch hoàn toàn sang chủ đề phục dựng hiện vật của AI. **→ Gợi ý:** Entdecken Sie die Entwicklung des Kulturerbes anhand historischer Archivfotos und des heutigen Aussehens. |
| **DE** | `/de/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Falsche Reihenfolge der Orte. **→ Gợi ý:** Hiển-Nhơn-Tor |
| **DE** | `/de/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Falsche Zuordnung der Orte. **→ Gợi ý:** Phu-Văn-Lâu-Pavillon |
| **DE** | `/de/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | ERINNERUNGSRESTAURIERUNG | 🟠 HIGH | `mistranslated` | Tiêu đề h1 dịch sai nghĩa so với bản gốc tiếng Việt. **→ Gợi ý:** FLUSS DER ZEIT |
| **EN** | `/en/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Nhầm lẫn thứ tự địa danh Đại Nội Huế và Cửa Hiển Nhơn. **→ Gợi ý:** Hien Nhon Gate |
| **EN** | `/en/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Nhầm lẫn vị trí của Phu Văn Lâu và Đại Nội Huế. **→ Gợi ý:** Phu Van Lau Pavilion |
| **ES** | `/es/dong-chay-thoi-gian` | `block[1]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm nay. | La IA reconstruye artefactos e imágenes patrimoniales basándose en archivos históricos fiables. | 🟠 HIGH | `mistranslated` | Nội dung block bị dịch nhầm thành tính năng phục dựng AI. **→ Gợi ý:** Explore la evolución del patrimonio a través de las capas de fotografías de archivo y la apariencia actual. |
| **ES** | `/es/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Confundido con la Ciudadela de Huế. **→ Gợi ý:** Puerta Hiển Nhơn |
| **ES** | `/es/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Error en el orden de los lugares. **→ Gợi ý:** Pabellón Phu Văn Lâu |
| **ES** | `/es/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | RESTAURACIÓN DE LA MEMORIA | 🟠 HIGH | `mistranslated` | Tiêu đề h1 không chính xác so với dòng chảy thời gian. **→ Gợi ý:** FLUJO DEL TIEMPO |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[11]` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | L'IA prédit l'aspect historique complet de l'artefact | 🟠 HIGH | `mistranslated` | Dịch sai ý nghĩa bước tái hiện chuyển đổi thành dự đoán hiện vật. **→ Gợi ý:** Connecter les photos d'archives et d'aujourd'hui en une perspective comparative fluide |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[1]` | Khám phá sự chuyển mình của di sản qua từng lớp ảnh tư liệu xưa và diện mạo hôm hôm nay. | L'IA reconstitue les artefacts et l'imagerie patrimoniale à partir d'archives historiques fiables. | 🟠 HIGH | `mistranslated` | Nội dung block bị lệch sang phần phục dựng AI thay vì so sánh ảnh xưa và nay. **→ Gợi ý:** Découvrez l'évolution du patrimoine à travers les couches d'archives photographiques et l'aspect d'aujourd'hui. |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Inversé avec la Cité Impériale de Huế. **→ Gợi ý:** Porte Hiển Nhơn |
| **FR** | `/fr/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Erreur d'ordre des lieux. **→ Gợi ý:** Pavillon Phu Văn Lâu |
| **FR** | `/fr/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | RESTAURATION DE LA MÉMOIRE | 🟠 HIGH | `mistranslated` | Tiêu đề h1 bị dịch sai thành khôi phục ký ức thay vì dòng chảy thời gian. **→ Gợi ý:** LE FIL DU TEMPS |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Nhầm lẫn địa danh Đại Nội Huế. **→ Gợi ý:** Hien Nhon門 |
| **JA** | `/ja/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Sai lệch vị trí địa danh. **→ Gợi ý:** Phu Van Lauパビリオン |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | Nhầm lẫn vị trí địa danh Huế. **→ Gợi ý:** 히엔년 문 |
| **KO** | `/ko/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | Nhầm lẫn thứ tự địa danh. **→ Gợi ý:** 푸반러우 |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[36]` | Cửa Hiển Nhơn | Đại Nội Huế | 🟠 HIGH | `mistranslated` | 错置为顺化皇城。 **→ Gợi ý:** 显敦门 |
| **ZH** | `/zh/dong-chay-thoi-gian` | `block[37]` | Phu Văn Lâu | Phu Văn Lâu | 🟠 HIGH | `mistranslated` | 地点顺序错乱。 **→ Gợi ý:** 夫文楼 |
