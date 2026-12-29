# Báo cáo Audit Đa ngôn ngữ: Tịnh Xá Bửu Viên - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/tinh-xa-buu-vien`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tinh-xa-buu-vien
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:24
- **Tổng số lỗi phát hiện**: `4`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/tinh-xa-buu-vien` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/tinh-xa-buu-vien` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/tinh-xa-buu-vien` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/tinh-xa-buu-vien` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/tinh-xa-buu-vien` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/tinh-xa-buu-vien` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/tinh-xa-buu-vien` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/tinh-xa-buu-vien` | `block[6]` | phường Long Xuyên | Long Xuyên Viertel | 🟠 HIGH | `mistranslated` | Long Xuyên là thành phố, không phải phường (Viertel). **→ Gợi ý:** Stadt Long Xuyên |
| **EN** | `/en/van-hoa/an-giang/tinh-xa-buu-vien` | `block[6]` | phường Long Xuyên | Long Xuyên Ward | 🟠 HIGH | `mistranslated` | Long Xuyên là thành phố, không phải phường. Phường trong địa chỉ này là phường Mỹ Long hoặc tương đương, cần kiểm tra lại. **→ Gợi ý:** Long Xuyên City |
| **ES** | `/es/van-hoa/an-giang/tinh-xa-buu-vien` | `block[6]` | phường Long Xuyên | barrio Long Xuyên | 🟠 HIGH | `mistranslated` | Long Xuyên là thành phố, không phải phường (barrio). **→ Gợi ý:** ciudad de Long Xuyên |
| **FR** | `/fr/van-hoa/an-giang/tinh-xa-buu-vien` | `block[6]` | phường Long Xuyên | quartier Long Xuyên | 🟠 HIGH | `mistranslated` | Long Xuyên là thành phố, không phải phường (quartier). **→ Gợi ý:** ville de Long Xuyên |
