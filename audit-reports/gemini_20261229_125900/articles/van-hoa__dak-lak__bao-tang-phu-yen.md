# Báo cáo Audit Đa ngôn ngữ: Bảo tàng Phú Yên - Đắk Lắk | Deep Culture

- **Route gốc**: `/van-hoa/dak-lak/bao-tang-phu-yen`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/bao-tang-phu-yen
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:09:31
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dak-lak/bao-tang-phu-yen` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | Stadtbezirk Tuy Hòa | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố, không phải Stadtbezirk. **→ Gợi ý:** Stadt Tuy Hòa |
| **EN** | `/en/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | Tuy Hoa Ward | 🟠 HIGH | `mistranslated` | Tuy Hòa ở Phú Yên là thành phố, không phải phường. **→ Gợi ý:** Tuy Hoa City |
| **ES** | `/es/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | barrio de Tuy Hòa | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố, không phải barrio. **→ Gợi ý:** ciudad de Tuy Hòa |
| **FR** | `/fr/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | quartier de Tuy Hòa | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố, không phải quận/phường (quartier). **→ Gợi ý:** ville de Tuy Hòa |
| **JA** | `/ja/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | トゥイホア街区 | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố trực thuộc tỉnh, không phải phường hay街区. **→ Gợi ý:** トゥイホア市 |
| **KO** | `/ko/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | 뚜이호아 방 | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố, dịch thành 방 (phường) là sai. **→ Gợi ý:** 뚜이호아 시 |
| **ZH** | `/zh/van-hoa/dak-lak/bao-tang-phu-yen` | `block[6]` | phường Tuy Hòa | 绥和坊 | 🟠 HIGH | `mistranslated` | Tuy Hòa là thành phố Phú Yên, không phải phường. **→ Gợi ý:** 绥和市 |
