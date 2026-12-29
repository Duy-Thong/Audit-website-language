# Báo cáo Audit Đa ngôn ngữ: Trợ lý Deep Culture | Deep Culture

- **Route gốc**: `/chat`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/chat
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:24:28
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
| **DE** | `/de/chat` | `block[6]` | tư liệu di sản xưa - nay khắp Việt Nam | Zeitstrahlen und 3D-restaurierten Artefakten in ganz Vietnam. | 🟠 HIGH | `mistranslated` | Dịch sai cụm 'tư liệu di sản xưa - nay' thành '3D-restaurierten Artefakten'. **→ Gợi ý:** Zeitstrahlen und Kulturerbe-Archiven von gestern bis heute in ganz Vietnam. |
| **ES** | `/es/chat` | `block[6]` | tư liệu di sản xưa - nay khắp Việt Nam | cronologías y artefactos restaurados en 3D en todo Vietnam. | 🟠 HIGH | `mistranslated` | Dịch sai cụm 'tư liệu di sản xưa - nay' thành 'artefactos restaurados en 3D'. **→ Gợi ý:** cronologías y archivos del patrimonio del pasado y del presente en todo Vietnam. |
| **FR** | `/fr/chat` | `block[6]` | tư liệu di sản xưa - nay khắp Việt Nam | les chronologies et les artefacts restaurés en 3D à travers le Vietnam. | 🟠 HIGH | `mistranslated` | Dịch sai cụm 'tư liệu di sản xưa - nay' thành 'artefacts restaurés en 3D'. **→ Gợi ý:** les chronologies et les archives du patrimoine d'hier à aujourd'hui à travers le Vietnam. |
