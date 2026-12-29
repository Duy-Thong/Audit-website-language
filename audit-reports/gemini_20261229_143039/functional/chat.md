# Báo cáo Audit Đa ngôn ngữ: Trợ lý Deep Culture | Deep Culture

- **Route gốc**: `/chat`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/chat
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:36:15
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/chat` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/chat` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/chat` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/chat` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/chat` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/chat` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/chat` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/chat` | `block[6]` | tư liệu di sản xưa - nay | 3D-restaurierten Artefakten | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. Bản gốc nói về tư liệu di sản xưa và nay, không phải chỉ là hiện vật phục dựng 3D. **→ Gợi ý:** Archiven des Kulturerbes von gestern und heute |
| **ES** | `/es/chat` | `block[6]` | tư liệu di sản xưa - nay | artefactos restaurados en 3D | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. Bản gốc nói về tư liệu di sản xưa và nay, không phải chỉ là hiện vật phục dựng 3D. **→ Gợi ý:** archivos del patrimonio de ayer y hoy |
| **FR** | `/fr/chat` | `block[6]` | tư liệu di sản xưa - nay | artefacts restaurés en 3D | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. Bản gốc nói về tư liệu di sản xưa và nay, không phải chỉ là hiện vật phục dựng 3D. **→ Gợi ý:** archives du patrimoine d'hier et d'aujourd'hui |
