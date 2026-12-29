# Báo cáo Audit Đa ngôn ngữ: Tịnh Xá Ngọc Giang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/tinh-xa-ngoc-giang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tinh-xa-ngoc-giang
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:03:33
- **Tổng số lỗi phát hiện**: `6`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/tinh-xa-ngoc-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **ZH** | `/zh/van-hoa/an-giang/tinh-xa-ngoc-giang` | `block[11]` | thời gian... maintained | 历经多代 maintained 的修行空间 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót từ tiếng Anh 'maintained' chưa được dịch sang tiếng Trung. **→ Gợi ý:** 历经多代维护的修行空间 |
| **DE** | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | `block[6]` | Die Buddhistisches Kloster Ngọc Giang | Die Buddhistisches Kloster Ngọc Giang | 🔵 LOW | `unnatural_phrasing` | Lỗi ngữ pháp giống tính từ định ngữ tiếng Đức (Die Buddhistische...). **→ Gợi ý:** Die Tịnh Xá Ngọc Giang befindet sich... |
| **DE** | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | `h1` | Tịnh Xá Ngọc Giang | Buddhistisches Kloster Ngọc Giang | 🔵 LOW | `unnatural_phrasing` | Tên riêng tịnh xá nên giữ nguyên thay vì dịch nghĩa kèm mạo từ dài dòng. **→ Gợi ý:** Tịnh Xá Ngọc Giang |
| **DE** | `/de/van-hoa/an-giang/tinh-xa-ngoc-giang` | `title` | Tịnh Xá Ngọc Giang - An Giang \| Deep Culture | Buddhistisches Kloster Ngọc Giang - An Giang \| Deep Culture | 🔵 LOW | `unnatural_phrasing` | Dùng từ định mạo từ sai ngữ pháp tiếng Đức, nên là 'Tịnh Xá Ngọc Giang' hoặc 'Tịnh-Xá-Kloster'. **→ Gợi ý:** Tịnh Xá Ngọc Giang - An Giang \| Deep Culture |
| **ES** | `/es/van-hoa/an-giang/tinh-xa-ngoc-giang` | `title` | Tịnh Xá Ngọc Giang - An Giang \| Deep Culture | Monasterio budista Ngọc Giang - An Giang \| Deep Culture | 🔵 LOW | `unnatural_phrasing` | Nên giữ nguyên tên gốc Tịnh Xá Ngọc Giang thay vì dịch nghĩa hoàn toàn. **→ Gợi ý:** Tịnh Xá Ngọc Giang - An Giang \| Deep Culture |
| **FR** | `/fr/van-hoa/an-giang/tinh-xa-ngoc-giang` | `title` | Tịnh Xá Ngọc Giang - An Giang \| Deep Culture | Monastère bouddhiste Ngọc Giang - An Giang \| Deep Culture | 🔵 LOW | `unnatural_phrasing` | Nên giữ nguyên tên riêng Tịnh Xá Ngọc Giang trong tiêu đề tiếng Pháp. **→ Gợi ý:** Tịnh Xá Ngọc Giang - An Giang \| Deep Culture |
