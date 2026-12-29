# Báo cáo Audit Đa ngôn ngữ: Chùa Linh Ứng - Ngũ Hành Sơn - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:07:17
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | `full_article` | Đà Nẵng | Linh-Ứng-Pagode - Ngũ-Hành-Sơn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (8/11 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **FR** | `/fr/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | `block[5]` | Chùa Linh Ứng Ngũ Hành Sơn - Ngôi Quốc tự giữa những vách đá Thủy Sơn | Pagode Linh Ứng des Monts des Cinq Éléments - Un pagode national parmi les parois rocheuses du mont Thủy Sơn | 🔵 LOW | `unnatural_phrasing` | Sai giống từ (Pagode là giống cái trong tiếng Pháp, phải dùng 'Une' thay vì 'Un') **→ Gợi ý:** Pagode Linh Ứng des Monts des Cinq Éléments - Une pagode nationale parmi les parois rocheuses du mont Thủy Sơn |
| **FR** | `/fr/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son` | `block[6]` | Chùa Linh Ứng (hay còn gọi là chùa Non Nước hoặc Chùa Ngoài) là ngôi chùa cổ kính và lâu đời nhất... | Le pagode Linh Ứng (également appelé pagode Non Nước ou pagode extérieure) est le plus ancien... | 🔵 LOW | `unnatural_phrasing` | Sai mạo từ và giống từ tiếng Pháp cho từ pagoda ('La pagode' thay vì 'Le pagode') **→ Gợi ý:** La pagode Linh Ứng (également appelée pagode Non Nước ou pagode extérieure) est la plus ancienne... |
