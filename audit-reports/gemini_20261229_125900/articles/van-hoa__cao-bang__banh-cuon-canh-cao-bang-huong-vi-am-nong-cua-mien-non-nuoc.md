# Báo cáo Audit Đa ngôn ngữ: BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:31
- **Tổng số lỗi phát hiện**: `11`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔵 LOW | 0 | 0 | 0 | 6 | **6** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `full_article` | Cao Bằng / | BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (22/23 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `full_article` | Cao Bằng / | BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (22/24 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `full_article` | Cao Bằng / | BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (22/23 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **JA** | `/ja/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[29]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🔵 LOW | `unnatural_phrasing` | Chứa từ tiếng Việt 'hương' chưa được dịch nghĩa sang tiếng Nhật. **→ Gợi ý:** 香村 Phia Thắp |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[19]` | bánh cuốn | 반쭈언 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm chưa đồng nhất với '반꾸온' ở các đoạn khác. **→ Gợi ý:** 반꾸온 |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[20]` | Bánh cuốn canh | 반쭈언까인 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm chưa đồng nhất với '반꾸온까인' ở các đoạn khác. **→ Gợi ý:** 반꾸온까인 |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[21]` | bánh cuốn canh | 반쭈언까인 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm chưa đồng nhất với '반꾸온까인' ở các đoạn khác. **→ Gợi ý:** 반꾸온까인 |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[23]` | bánh cuốn Cao Bằng | Cao Bằng 반쭈언 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm chưa đồng nhất với '반꾸온' ở các đoạn khác. **→ Gợi ý:** Cao Bằng 반꾸온 |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[24]` | Bánh cuốn Cao Bằng | Cao Bằng 반쭈언 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm chưa đồng nhất với '반꾸온' ở các đoạn khác. **→ Gợi ý:** Cao Bằng 반꾸온 |
| **KO** | `/ko/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[29]` | Làng hương Phia Thắp | hương Phia Thắp 마을 | 🔵 LOW | `unnatural_phrasing` | Chứa từ tiếng Việt 'hương' chưa được dịch nghĩa sang tiếng Hàn. **→ Gợi ý:** 피아탑 향 마을 |
| **ZH** | `/zh/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc` | `block[29]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🔵 LOW | `unnatural_phrasing` | Chứa từ tiếng Việt 'hương' chưa được dịch nghĩa sang tiếng Trung. **→ Gợi ý:** 平塔香村 |
