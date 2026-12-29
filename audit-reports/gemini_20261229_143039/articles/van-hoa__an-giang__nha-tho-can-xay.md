# Báo cáo Audit Đa ngôn ngữ: Nhà thờ Cần Xây - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/nha-tho-can-xay`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/nha-tho-can-xay
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:58
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/nha-tho-can-xay` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | Pfarrer Năng Gù Collot | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** Pfarrer Collot der Pfarrei Năng Gù |
| **EN** | `/en/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | parish priest Nang Gu Collot | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** priest Collot of Nang Gu parish |
| **ES** | `/es/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | párroco Năng Gù Collot | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** párroco Collot de la Parroquia Năng Gù |
| **FR** | `/fr/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | curé Năng Gù Collot | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** curé Collot de la paroisse de Năng Gù |
| **JA** | `/ja/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | ナングー・コロ神父 | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** ナングー教区のコロ神父 |
| **KO** | `/ko/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | 나응구 꼴로 신부 | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** 나응구 교구의 꼴로 신부 |
| **ZH** | `/zh/van-hoa/an-giang/nha-tho-can-xay` | `block[8]` | cha sở Năng Gù Collot | 本堂神父Năng Gù Collot | 🟠 HIGH | `mistranslated` | Tên riêng 'Năng Gù' bị hiểu nhầm là tên linh mục thay vì tên địa danh/giáo xứ. **→ Gợi ý:** Năng Gù堂区的Collot神父 |
