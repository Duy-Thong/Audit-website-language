# Báo cáo Audit Đa ngôn ngữ: Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Huế | Deep Culture

- **Route gốc**: `/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:04
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | `full_article` | Huế / | Bún bò Huế - Tinh hoa ẩm thực đất cố đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/19 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | `full_article` | Huế / | Bún bò Huế - Tinh hoa ẩm thực đất cố đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/19 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do` | `full_article` | Huế / | Bún bò Huế - Tinh hoa ẩm thực đất cố đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (18/19 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
