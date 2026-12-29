# Báo cáo Audit Đa ngôn ngữ: Chùa Hương Tích - Đắk Lắk | Deep Culture

- **Route gốc**: `/van-hoa/dak-lak/chua-huong-tich`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/chua-huong-tich
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:10:01
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dak-lak/chua-huong-tich` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | Đền thờ Lương Văn Chánh | 🔵 LOW | `untranslated` | Tên đền chưa được dịch sang tiếng Đức **→ Gợi ý:** Lương-Văn-Chánh-Tempel |
| **EN** | `/en/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | thờ Lương Văn Chánh Temple | 🔵 LOW | `unnatural_phrasing` | Thừa chữ thờ trong cụm tên riêng Đền thờ Lương Văn Chánh bằng tiếng Anh **→ Gợi ý:** Lương Văn Chánh Temple |
| **ES** | `/es/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | Đền thờ Lương Văn Chánh | 🔵 LOW | `untranslated` | Tên đền chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Templo Lương Văn Chánh |
| **FR** | `/fr/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | Đền thờ Lương Văn Chánh | 🔵 LOW | `untranslated` | Tên đền chưa được dịch sang tiếng Pháp **→ Gợi ý:** Temple de Lương Văn Chánh |
| **JA** | `/ja/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | thờ Lương Văn Chánh祠 | 🔵 LOW | `unnatural_phrasing` | Còn sót từ thờ tiếng Việt trong tên địa điểm tiếng Nhật **→ Gợi ý:** ルオン・ヴァン・チャイン祠 |
| **KO** | `/ko/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | thờ Lương Văn Chánh 사당 | 🔵 LOW | `unnatural_phrasing` | Còn sót từ thờ tiếng Việt trong tên địa điểm tiếng Hàn **→ Gợi ý:** 쯔엉반인 사당 |
| **ZH** | `/zh/van-hoa/dak-lak/chua-huong-tich` | `block[21]` | Đền thờ Lương Văn Chánh | thờ Lương Văn Chánh庙 | 🔵 LOW | `unnatural_phrasing` | Còn sót từ thờ tiếng Việt trong tên địa điểm tiếng Trung **→ Gợi ý:** 梁文政庙 |
