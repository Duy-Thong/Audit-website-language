# Báo cáo Audit Đa ngôn ngữ: Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Toàn quốc | Deep Culture

- **Route gốc**: `/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:24
- **Tổng số lỗi phát hiện**: `5`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | `full_article` | Toàn quốc / | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (17/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **EN** | `/en/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | `full_article` | Toàn quốc / | Cải lương in its early days | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (16/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch EN). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang English. |
| **ES** | `/es/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | `full_article` | Toàn quốc / | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (17/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | `full_article` | Toàn quốc / | Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (17/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **KO** | `/ko/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co` | `block[16]` | Cây đàn guitar phím lõm | 돌기타 | 🟠 HIGH | `mistranslated` | Dịch sai tên nhạc cụ (guitar phím lõm thành 'đàn đá' hoặc dịch lỏng lẻo). **→ Gợi ý:** 음각 기타 |
