# Báo cáo Audit Đa ngôn ngữ: Chùa Vạn Phước - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-van-phuoc`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-van-phuoc
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:38
- **Tổng số lỗi phát hiện**: `9`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-van-phuoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-van-phuoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-van-phuoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-van-phuoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-van-phuoc` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-van-phuoc` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-van-phuoc` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/chua-van-phuoc` | `block[14]` | Nhà thờ Cần Xây | Nhà thờ Cần Xây | 🔵 LOW | `untranslated` | Cần dịch từ 'Nhà thờ' sang tiếng Đức. **→ Gợi ý:** Cần-Xây-Kirche |
| **DE** | `/de/van-hoa/an-giang/chua-van-phuoc` | `block[15]` | Chùa Serey Meang Kolsakor | Chùa Serey Meang Kolsakor | 🔵 LOW | `untranslated` | Cần dịch từ 'Chùa' sang tiếng Đức. **→ Gợi ý:** Pagode Serey Meang Kolsakor |
| **DE** | `/de/van-hoa/an-giang/chua-van-phuoc` | `block[16]` | Chùa Vạn Đức | Chùa Vạn Đức | 🔵 LOW | `untranslated` | Cần dịch từ 'Chùa' sang tiếng Đức. **→ Gợi ý:** Pagode Vạn Đức |
| **ES** | `/es/van-hoa/an-giang/chua-van-phuoc` | `block[14]` | Nhà thờ Cần Xây | Nhà thờ Cần Xây | 🔵 LOW | `untranslated` | Cần dịch từ 'Nhà thờ' sang tiếng Tây Ban Nha. **→ Gợi ý:** Catedral Cần Xây |
| **ES** | `/es/van-hoa/an-giang/chua-van-phuoc` | `block[15]` | Chùa Serey Meang Kolsakor | Chùa Serey Meang Kolsakor | 🔵 LOW | `untranslated` | Cần dịch từ 'Chùa' sang tiếng Tây Ban Nha. **→ Gợi ý:** Pagoda Serey Meang Kolsakor |
| **ES** | `/es/van-hoa/an-giang/chua-van-phuoc` | `block[16]` | Chùa Vạn Đức | Chùa Vạn Đức | 🔵 LOW | `untranslated` | Cần dịch từ 'Chùa' sang tiếng Tây Ban Nha. **→ Gợi ý:** Pagoda Vạn Đức |
| **FR** | `/fr/van-hoa/an-giang/chua-van-phuoc` | `block[14]` | Nhà thờ Cần Xây | Nhà thờ Cần Xây | 🔵 LOW | `untranslated` | Tên địa danh/công trình cần được giữ nguyên hoặc dịch nếu có tên quốc tế, nhưng không nên để nguyên cụm tiếng Việt nếu có thể dịch nghĩa. **→ Gợi ý:** Cathédrale Cần Xây |
| **FR** | `/fr/van-hoa/an-giang/chua-van-phuoc` | `block[15]` | Chùa Serey Meang Kolsakor | Chùa Serey Meang Kolsakor | 🔵 LOW | `untranslated` | Từ 'Chùa' nên được dịch sang tiếng Pháp để đồng bộ với các mục khác. **→ Gợi ý:** Pagode Serey Meang Kolsakor |
| **FR** | `/fr/van-hoa/an-giang/chua-van-phuoc` | `block[16]` | Chùa Vạn Đức | Chùa Vạn Đức | 🔵 LOW | `untranslated` | Từ 'Chùa' nên được dịch sang tiếng Pháp. **→ Gợi ý:** Pagode Vạn Đức |
