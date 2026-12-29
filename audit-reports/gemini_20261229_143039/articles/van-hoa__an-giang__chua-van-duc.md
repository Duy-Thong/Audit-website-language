# Báo cáo Audit Đa ngôn ngữ: Chùa Vạn Đức - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-van-duc`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-van-duc
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:33
- **Tổng số lỗi phát hiện**: `6`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-van-duc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-van-duc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-van-duc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-van-duc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-van-duc` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-van-duc` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-van-duc` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/chua-van-duc` | `block[14]` | Chùa Bình An | Chùa Bình An | 🔵 LOW | `untranslated` | Cần dịch từ 'Chùa' sang 'Pagode' để đồng bộ với các mục khác trong bài. **→ Gợi ý:** Pagode Bình An |
| **DE** | `/de/van-hoa/an-giang/chua-van-duc` | `block[15]` | Bảo tàng An Giang | Bảo tàng An Giang | 🔵 LOW | `untranslated` | Cần dịch 'Bảo tàng' sang tiếng Đức. **→ Gợi ý:** Museum An Giang |
| **ES** | `/es/van-hoa/an-giang/chua-van-duc` | `block[14]` | Chùa Bình An | Chùa Bình An | 🔵 LOW | `untranslated` | Cần dịch 'Chùa' sang 'Pagoda' để đồng bộ. **→ Gợi ý:** Pagoda Bình An |
| **ES** | `/es/van-hoa/an-giang/chua-van-duc` | `block[15]` | Bảo tàng An Giang | Bảo tàng An Giang | 🔵 LOW | `untranslated` | Cần dịch 'Bảo tàng' sang tiếng Tây Ban Nha. **→ Gợi ý:** Museo de An Giang |
| **FR** | `/fr/van-hoa/an-giang/chua-van-duc` | `block[14]` | Chùa Bình An | Chùa Bình An | 🔵 LOW | `untranslated` | Tên riêng di tích cần được dịch hoặc giữ nguyên theo quy ước thống nhất, ở đây nên là 'Pagode Bình An' để đồng bộ với các mục khác. **→ Gợi ý:** Pagode Bình An |
| **FR** | `/fr/van-hoa/an-giang/chua-van-duc` | `block[15]` | Bảo tàng An Giang | Bảo tàng An Giang | 🔵 LOW | `untranslated` | Tên địa danh/cơ quan cần được dịch sang tiếng Pháp để người đọc dễ hiểu. **→ Gợi ý:** Musée d'An Giang |
