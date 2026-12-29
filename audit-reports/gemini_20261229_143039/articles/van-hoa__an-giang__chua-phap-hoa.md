# Báo cáo Audit Đa ngôn ngữ: Chùa Pháp Hoa - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-phap-hoa`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phap-hoa
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:07
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-phap-hoa` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-phap-hoa` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-phap-hoa` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-phap-hoa` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-phap-hoa` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-phap-hoa` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-phap-hoa` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **JA** | `/ja/van-hoa/an-giang/chua-phap-hoa` | `block[6]` | phường Đông Xuyên, thành phố Long Xuyên (nay là phường Long Xuyên, tỉnh An Giang) | アンヤン省ロンスエン坊（旧ドンスエン坊） | 🟠 HIGH | `mistranslated` | Thông tin địa danh bị sai lệch, phường Long Xuyên không phải là tên mới của phường Đông Xuyên. **→ Gợi ý:** アンヤン省ロンスエン市ドンスエン坊 |
| **KO** | `/ko/van-hoa/an-giang/chua-phap-hoa` | `block[6]` | phường Đông Xuyên, thành phố Long Xuyên (nay là phường Long Xuyên, tỉnh An Giang) | 안장성 롱쑤옌시(구 동쑤옌坊) 하호앙호 거리 | 🟠 HIGH | `mistranslated` | Thông tin địa danh bị sai lệch, phường Long Xuyên không phải là tên mới của phường Đông Xuyên. **→ Gợi ý:** 안장성 롱쑤옌시 동쑤옌坊 하호앙호 거리 |
| **ZH** | `/zh/van-hoa/an-giang/chua-phap-hoa` | `block[6]` | phường Đông Xuyên, thành phố Long Xuyên (nay là phường Long Xuyên, tỉnh An Giang) | 安江省龙川坊（原龙川市）东川坊 | 🟠 HIGH | `mistranslated` | Thông tin địa danh bị sai lệch, phường Long Xuyên không phải là tên mới của phường Đông Xuyên. **→ Gợi ý:** 安江省龙川市东川坊 |
