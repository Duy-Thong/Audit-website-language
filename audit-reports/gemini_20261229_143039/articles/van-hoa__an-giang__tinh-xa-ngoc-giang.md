# Báo cáo Audit Đa ngôn ngữ: Tịnh Xá Ngọc Giang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/tinh-xa-ngoc-giang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tinh-xa-ngoc-giang
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:34
- **Tổng số lỗi phát hiện**: `1`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | `block[6]` | Die Buddhistisches Kloster Ngọc Giang | Die Buddhistisches Kloster Ngọc Giang | 🔵 LOW | `unnatural_phrasing` | Sai ngữ pháp tiếng Đức (danh từ 'Kloster' là trung tính, nên dùng 'Das'). **→ Gợi ý:** Das Buddhistische Kloster Ngọc Giang |
