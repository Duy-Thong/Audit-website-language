# Báo cáo Audit Giao diện UI (i18n): `chatbot`

- **Nhóm key**: `chatbot` (`94` keys)
- **Route áp dụng**: `/chat`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:36:04 +07
- **Tổng số lỗi phát hiện**: `10`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/chat` | `data/i18n/en.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/chat` | `data/i18n/ja.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/chat` | `data/i18n/ko.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/chat` | `data/i18n/zh.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/chat` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |
| **DE** (German (Deutsch)) | `/de/chat` | `data/i18n/de.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |
| **ES** (Spanish (Español)) | `/es/chat` | `data/i18n/es.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/chat` | `chatbot.mobileWelcomeTextSuffix` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und 3D-restaurierten Artefakten in ganz Vietnam. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Đức đề cập đến '3D-restaurierten Artefakten' (hiện vật phục dựng 3D) không có trong văn bản gốc tiếng Việt. **→ Gợi ý:** . Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und Archiven des Kulturerbes in ganz Viet… |
| **ES** | `/es/chat` | `chatbot.mobileWelcomeTextSuffix` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y artefactos restaurados en 3D en todo Vietnam. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Tây Ban Nha đề cập đến 'artefactos restaurados en 3D' (hiện vật phục dựng 3D) không có trong văn bản gốc tiếng Việt. **→ Gợi ý:** . Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y archivos del patrimonio en todo Vie… |
| **FR** | `/fr/chat` | `chatbot.mobileWelcomeTextSuffix` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos questions sur les chronologies et les artefacts restaur… | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Pháp đề cập đến 'artefacts restaurés en 3D' (hiện vật phục dựng 3D) không có trong văn bản gốc tiếng Việt. **→ Gợi ý:** . Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos questions sur les chronologies et l… |
| **DE** | `/de/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | Podcast-Erzählung (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** Podcast-Erzählung |
| **EN** | `/en/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | Podcast Narration (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** Podcast Narration |
| **ES** | `/es/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | Narración de Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** Narración de Podcast |
| **FR** | `/fr/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | Narration Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** Narration Podcast |
| **JA** | `/ja/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | 音声ポッドキャスト (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** 音声ポッドキャスト |
| **KO** | `/ko/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | 팟캐스트 해설 (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** 팟캐스트 해설 |
| **ZH** | `/zh/chat` | `chatbot.placeDetail.podcastFeatureLabel` | Podcast thuyết minh | 语音播客 (VI) | 🔵 LOW | `unnatural_phrasing` | Việc thêm hậu tố (VI) vào nhãn UI là không cần thiết và gây khó hiểu cho người dùng quốc tế. **→ Gợi ý:** 语音播客 |
