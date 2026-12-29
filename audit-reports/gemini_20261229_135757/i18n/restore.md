# Báo cáo Audit Giao diện UI (i18n): `restore`

- **Nhóm key**: `restore` (`159` keys)
- **Route áp dụng**: `/dong-chay-thoi-gian`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:00:48 +07
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/dong-chay-thoi-gian` | `data/i18n/en.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/dong-chay-thoi-gian` | `data/i18n/ja.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/dong-chay-thoi-gian` | `data/i18n/ko.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/dong-chay-thoi-gian` | `data/i18n/zh.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/dong-chay-thoi-gian` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/dong-chay-thoi-gian` | `data/i18n/de.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/dong-chay-thoi-gian` | `data/i18n/es.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/dong-chay-thoi-gian` | `restore.steps.s3Desc` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | KI prognostiziert das vollständige historische Erscheinungsbild des Artefakts | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Đức sai nghĩa, không phản ánh việc kết nối ảnh xưa và nay. **→ Gợi ý:** Verknüpfung von historischen Archivfotos und aktuellen Ansichten zu einer nahtlosen Vergleichsansicht |
| **ES** | `/es/dong-chay-thoi-gian` | `restore.steps.s3Desc` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | La IA predice el aspecto histórico completo del artefacto | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Tây Ban Nha bị lệch nghĩa so với việc đối chiếu ảnh xưa và nay. **→ Gợi ý:** Conectar fotos de archivos históricos y vistas actuales en una perspectiva comparativa fluida |
| **FR** | `/fr/dong-chay-thoi-gian` | `restore.steps.s3Desc` | Kết nối tư liệu ảnh xưa và ảnh nay thành góc nhìn đối chiếu liền mạch | L'IA prédit l'aspect historique complet de l'artefact | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Pháp bị lệch nghĩa so với nội dung kết nối ảnh xưa và nay. **→ Gợi ý:** Connecter des photos d'archives et des vues actuelles en une vue comparative fluide |
