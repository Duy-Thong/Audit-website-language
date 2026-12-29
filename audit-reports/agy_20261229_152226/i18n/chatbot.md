# Báo cáo Audit UI i18n — Nhóm `chatbot`

- **Route / Nguồn:** `data/i18n/{vi,en,ja,ko,zh,fr,de,es}.json` → nhóm `chatbot` (`94` UI keys)
- **Người đánh giá:** AGY (Giai đoạn 1 — i18n)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | Mức độ cao nhất | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---:|---:|---:|---:|---:|
| `en` (English) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | 🟠 HIGH | 1 | 0 | 1 | 0 | 0 |

## Chi tiết lỗi cần rà soát

| Locale | Mức độ | Key i18n | Vị trí / Route | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `chatbot.mobileWelcomeTextSuffix` | Widget Chatbot (toàn site) & `/chat` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und 3D-restaurierten Artefakten in ganz Vietnam. | `mistranslated` | Dịch 'tư liệu di sản xưa - nay' thành '3D-restaurierten Artefakten' (hiện vật phục dựng 3D). **→ Gợi ý:** . Ich helfe Ihnen beim Nachschlagen historischer Denkmäler, der Ursprünge von Festen, Handwerksdörfern, traditioneller Küche sowie bei Fragen zu Zeitstrahlen und Kulturerbe-Archiven von damals und heute in ganz Vietnam. |
| `es` | 🟠 HIGH | `chatbot.mobileWelcomeTextSuffix` | Widget Chatbot (toàn site) & `/chat` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y artefactos restaurados en 3D en todo Vietnam. | `mistranslated` | Dịch 'tư liệu di sản xưa - nay' thành 'artefactos restaurados en 3D' (hiện vật phục dựng 3D). **→ Gợi ý:** . Puedo ayudarte a consultar monumentos históricos, el origen de festivales, pueblos artesanales, gastronomía tradicional o responder preguntas sobre cronologías y archivos patrimoniales de ayer y hoy en todo Vietnam. |
| `fr` | 🟠 HIGH | `chatbot.mobileWelcomeTextSuffix` | Widget Chatbot (toàn site) & `/chat` | . Tôi có thể giúp bạn tìm kiếm, tra cứu nhanh về di tích lịch sử, nguồn gốc lễ hội, tư liệu làng nghề, ẩm thực truyền thống, hoặc giải đáp các câu hỏi về các mốc thời gian và tư liệu di sản xưa - nay khắp Việt Nam. | . Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos questions sur les chronologies et les artefacts restaurés en 3D à travers... | `mistranslated` | Dịch 'tư liệu di sản xưa - nay' thành 'artefacts restaurés en 3D' (hiện vật phục dựng 3D). **→ Gợi ý:** . Je peux vous aider à rechercher des monuments historiques, les origines des festivals, des villages d'artisanat, la gastronomie traditionnelle, ou répondre à vos questions sur les chronologies et les archives patrim... |
