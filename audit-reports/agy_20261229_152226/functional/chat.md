# Báo cáo Audit Trang Chức Năng — `/chat`

- **Route:** `/chat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/chat
- **Nguồn dữ liệu:** `data/functional/by-slug/chat.json`
- **Người đánh giá:** AGY (Giai đoạn 2 — Functional)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/chat | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/chat | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/chat | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/chat | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/chat | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/chat | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/chat | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |

## Chi tiết lỗi cần rà soát

| Locale | Mức độ | Trường (`field`) | Nguồn / Vị trí sửa | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5]` | i18n nhóm `chatbot.*` | Xin chào! Tôi là Trợ lý AI của Deep Culture . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa... | Hallo! Ich bin der Deep Culture KI-Assistent . Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und 3D-restaurierten Artefakten in... | `mistranslated` | Dùng thuật ngữ cũ '3D-restaurierten Artefakten' (hiện vật phục dựng 3D) thay vì 'tư liệu di sản xưa - nay'. **→ Gợi ý:** Hallo! Ich bin der Deep Culture KI-Assistent. Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und Kulturerbe-... |
| `es` | 🟠 HIGH | `blocks[5]` | i18n nhóm `chatbot.*` | Xin chào! Tôi là Trợ lý AI của Deep Culture . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa... | ¡Hola! Soy el Asistente de IA Deep Culture . Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y artefactos restaurados en 3D e... | `mistranslated` | Dùng thuật ngữ cũ 'artefactos restaurados en 3D' (hiện vật phục dựng 3D) thay vì 'tư liệu di sản xưa - nay'. **→ Gợi ý:** ¡Hola! Soy el Asistente de IA Deep Culture. Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y archivos pa... |
| `fr` | 🟠 HIGH | `blocks[5]` | i18n nhóm `chatbot.*` | Xin chào! Tôi là Trợ lý AI của Deep Culture . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa... | Bonjour ! Je suis l' Assistant IA Deep Culture . Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos questions sur les chronolo... | `mistranslated` | Dùng thuật ngữ cũ 'artefacts restaurés en 3D' (hiện vật phục dựng 3D) thay vì 'tư liệu di sản xưa - nay'; thừa khoảng trắng sau dấu nháy đơn ở 'l\' Assistant'. **→ Gợi ý:** Bonjour ! Je suis l'Assistant IA Deep Culture. Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos question... |
