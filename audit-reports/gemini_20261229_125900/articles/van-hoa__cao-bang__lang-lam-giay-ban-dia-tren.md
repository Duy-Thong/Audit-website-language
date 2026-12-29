# Báo cáo Audit Đa ngôn ngữ: Làng Làm Giấy Bản Dìa Trên - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:05:46
- **Tổng số lỗi phát hiện**: `5`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **KO** | `/ko/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | `title` | Làng Làm Giấy Bản Dìa Trên - Cao Bằng | 라오까이 디아트렌 전통 종이 마을 - 까오방 | 🟠 HIGH | `mistranslated` | Nhầm lẫn địa danh Cao Bằng thành Lào Cai **→ Gợi ý:** 디아트렌 전통 종이 마을 - 까오방 |
| **JA** | `/ja/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🔵 LOW | `untranslated` | Từ Làng bị bỏ sót chưa dịch sang tiếng Nhật **→ Gợi ý:** Làng hương Phia Thắp村 |
| **JA** | `/ja/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | `block[15]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen伝統工芸村 | 🔵 LOW | `untranslated` | Thiếu từ Làng nghề cho chữ rèn **→ Gợi ý:** Phúc Sen鍛冶伝統工芸村 |
| **KO** | `/ko/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp 마을 | 🔵 LOW | `untranslated` | Chưa dịch từ hương (làm hương) sang tiếng Hàn **→ Gợi ý:** 피아탑 향 마을 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🔵 LOW | `untranslated` | Chưa dịch từ hương sang tiếng Trung **→ Gợi ý:** 坡塔制香村 |
