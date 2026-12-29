# Báo cáo Audit Đa ngôn ngữ: Chùa Hang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-hang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-hang
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:01:38
- **Tổng số lỗi phát hiện**: `2`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-hang` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **FR** | `/fr/van-hoa/an-giang/chua-hang` | `block[6]` | Chùa Hang, tên chính thức là Phước Điền Tự | Le pagode Hang, officiellement nommé Phước Điền Tự | 🔵 LOW | `unnatural_phrasing` | Sai giống từ tiếng Pháp cho từ pagoda (phải dùng La pagode). **→ Gợi ý:** La pagode Hang, officiellement nommée Phước Điền Tự |
| **FR** | `/fr/van-hoa/an-giang/chua-hang` | `description` | Di tích Danh thắng Quốc gia nổi tiếng nằm lưng chừng sườn núi Sam kỳ vĩ. | Célèbre site classé patrimoine national, niché à mi-pente du majestueux mont Sam. Le pagode bénéficie d'une situation unique avec une série de grottes... | 🔵 LOW | `unnatural_phrasing` | Sai giống từ (Le pagode thay vì La pagode). **→ Gợi ý:** La pagode bénéficie d'une situation unique avec une série de grottes... |
