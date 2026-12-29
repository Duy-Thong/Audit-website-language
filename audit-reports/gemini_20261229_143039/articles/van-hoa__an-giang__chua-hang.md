# Báo cáo Audit Đa ngôn ngữ: Chùa Hang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-hang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-hang
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:40:46
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-hang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-hang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-hang` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-hang` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-hang` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/chua-hang` | `block[15]` | Chùa Ông Bắc (Bắc Đế Miếu) | Chùa Ông Bắc (Bắc Đế Miếu) | 🔵 LOW | `untranslated` | Tên di tích cần được dịch sang tiếng Đức. **→ Gợi ý:** Ông-Bắc-Pagode (Bắc-Đế-Tempel) |
| **DE** | `/de/van-hoa/an-giang/chua-hang` | `block[17]` | Đền Phật Ngọc | Đền Phật Ngọc | 🔵 LOW | `untranslated` | Tên di tích cần được dịch sang tiếng Đức. **→ Gợi ý:** Smaragd-Buddha-Tempel |
| **EN** | `/en/van-hoa/an-giang/chua-hang` | `block[15]` | Chùa Ông Bắc (Bắc Đế Miếu) | Ông Bắc (Bac De Mieu) Pagoda | 🔵 LOW | `unnatural_phrasing` | Cách đặt tên chưa nhất quán với các mục khác, nên giữ nguyên tên gốc hoặc phiên âm chuẩn. **→ Gợi ý:** Ông Bắc Pagoda (Bắc Đế Miếu) |
| **ES** | `/es/van-hoa/an-giang/chua-hang` | `block[15]` | Chùa Ông Bắc (Bắc Đế Miếu) | Chùa Ông Bắc (Bắc Đế Miếu) | 🔵 LOW | `untranslated` | Tên di tích cần được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Pagoda Ông Bắc (Bắc Đế Miếu) |
| **ES** | `/es/van-hoa/an-giang/chua-hang` | `block[17]` | Đền Phật Ngọc | Đền Phật Ngọc | 🔵 LOW | `untranslated` | Tên di tích cần được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Templo del Buda de Esmeralda |
| **FR** | `/fr/van-hoa/an-giang/chua-hang` | `block[15]` | Chùa Ông Bắc (Bắc Đế Miếu) | Chùa Ông Bắc (Bắc Đế Miếu) | 🔵 LOW | `untranslated` | Tên địa danh/di tích cần được dịch hoặc chú thích thay vì để nguyên tiếng Việt. **→ Gợi ý:** Pagode Ông Bắc (Bắc Đế Miếu) |
| **FR** | `/fr/van-hoa/an-giang/chua-hang` | `block[17]` | Đền Phật Ngọc | Đền Phật Ngọc | 🔵 LOW | `untranslated` | Tên di tích cần được dịch sang tiếng Pháp. **→ Gợi ý:** Temple du Bouddha d'Émeraude |
