# Báo cáo Audit Đa ngôn ngữ: Đền thờ Lương Văn Chánh - Đắk Lắk | Deep Culture

- **Route gốc**: `/van-hoa/dak-lak/den-tho-luong-van-chanh`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/den-tho-luong-van-chanh
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:11:04
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dak-lak/den-tho-luong-van-chanh` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/dak-lak/den-tho-luong-van-chanh` | `full_article` | Đắk Lắk | National Relic: Lương Văn Chánh Tomb and Temple – The Mark of the Land Opener of Phú Yên | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (9/12 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch EN). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang English. |
| **ES** | `/es/van-hoa/dak-lak/den-tho-luong-van-chanh` | `full_article` | Đắk Lắk | Templo de Lương Văn Chánh | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (10/13 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/dak-lak/den-tho-luong-van-chanh` | `full_article` | Đắk Lắk | Temple de Lương Văn Chánh | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (10/14 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
