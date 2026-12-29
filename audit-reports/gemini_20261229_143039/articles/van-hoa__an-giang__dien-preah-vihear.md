# Báo cáo Audit Đa ngôn ngữ: Điện Preah Vihear - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/dien-preah-vihear`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/dien-preah-vihear
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:48
- **Tổng số lỗi phát hiện**: `5`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/dien-preah-vihear` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/dien-preah-vihear` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/dien-preah-vihear` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/dien-preah-vihear` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/dien-preah-vihear` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/dien-preah-vihear` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/dien-preah-vihear` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/an-giang/dien-preah-vihear` | `block[6]` | chùa Chùa Serey Meang Kolsakor | Serey Meang Kolsakor Pagoda | 🔵 LOW | `unnatural_phrasing` | Bản gốc tiếng Việt bị lặp từ 'chùa', bản dịch đã lược bỏ nhưng cần kiểm tra tính chính xác của tên riêng. **→ Gợi ý:** Serey Meang Kolsakor Pagoda |
| **ES** | `/es/van-hoa/an-giang/dien-preah-vihear` | `block[6]` | chùa Chùa Serey Meang Kolsakor | pagoda Chùa Serey Meang Kolsakor | 🔵 LOW | `unnatural_phrasing` | Bản dịch giữ nguyên lỗi lặp từ 'Chùa' của bản gốc tiếng Việt. **→ Gợi ý:** pagoda Serey Meang Kolsakor |
| **JA** | `/ja/van-hoa/an-giang/dien-preah-vihear` | `block[6]` | chùa Chùa Serey Meang Kolsakor | セレイメアンコルサコル寺院 | 🔵 LOW | `unnatural_phrasing` | Bản gốc tiếng Việt bị lặp từ 'chùa', bản dịch đã xử lý tốt. **→ Gợi ý:** セレイメアンコルサコル寺院 |
| **KO** | `/ko/van-hoa/an-giang/dien-preah-vihear` | `block[6]` | chùa Chùa Serey Meang Kolsakor | 쩌우 세레이 미앙 꼴사꼬 사찰 | 🔵 LOW | `unnatural_phrasing` | Bản gốc tiếng Việt bị lặp từ 'chùa', bản dịch đã xử lý tốt. **→ Gợi ý:** 세레이 미앙 꼴사꼬 사찰 |
| **ZH** | `/zh/van-hoa/an-giang/dien-preah-vihear` | `block[6]` | chùa Chùa Serey Meang Kolsakor | Serey Meang Kolsakor寺院 | 🔵 LOW | `unnatural_phrasing` | Bản gốc tiếng Việt bị lặp từ 'chùa', bản dịch đã xử lý tốt. **→ Gợi ý:** Serey Meang Kolsakor寺院 |
