# Báo cáo Audit Đa ngôn ngữ: Dòng chảy thời gian - Di sản xưa và nay | Deep Culture

- **Route gốc**: `/dong-chay-thoi-gian`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/dong-chay-thoi-gian
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:00:47
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/dong-chay-thoi-gian` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/dong-chay-thoi-gian` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/dong-chay-thoi-gian` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/dong-chay-thoi-gian` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/dong-chay-thoi-gian` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/dong-chay-thoi-gian` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/dong-chay-thoi-gian` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | ERINNERUNGSRESTAURIERUNG | 🟠 HIGH | `mistranslated` | Dịch sai tiêu đề H1 thành phục hồi ký ức thay vì dòng chảy thời gian **→ Gợi ý:** FLUSS DER ZEIT |
| **ES** | `/es/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | RESTAURACIÓN DE LA MEMORIA | 🟠 HIGH | `mistranslated` | Dịch sai tiêu đề H1 thành phục hồi ký ức thay vì dòng chảy thời gian **→ Gợi ý:** FLUJO DEL TIEMPO |
| **FR** | `/fr/dong-chay-thoi-gian` | `h1` | DÒNG CHẢY THỜI GIAN | RESTAURATION DE LA MÉMOIRE | 🟠 HIGH | `mistranslated` | Dịch sai tiêu đề H1 thành 'Phục hồi ký ức' thay vì 'Dòng chảy thời gian' **→ Gợi ý:** FIL DU TEMPS |
