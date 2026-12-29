# Báo cáo Audit Đa ngôn ngữ: Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Toàn quốc | Deep Culture

- **Route gốc**: `/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:45
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `full_article` | Toàn quốc / | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (19/20 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `full_article` | Toàn quốc / | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (19/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `full_article` | Toàn quốc / | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (19/21 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **EN** | `/en/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `title` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔵 LOW | `untranslated` | Tiêu đề chưa được dịch sang tiếng Anh. **→ Gợi ý:** Mr. Dien and the old book pages on Hoang Hoa Tham street - Nationwide \| Deep Culture |
| **JA** | `/ja/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `title` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔵 LOW | `untranslated` | Tiêu đề chưa được dịch sang tiếng Nhật. **→ Gợi ý:** ディエンさんとホアンホアタム通りの古本 - 全国 \| Deep Culture |
| **KO** | `/ko/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `title` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔵 LOW | `untranslated` | Tiêu đề chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 디엔 아저씨와 호앙호아탐 거리의 헌책들 - 전국 \| Deep Culture |
| **ZH** | `/zh/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham` | `title` | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám | 🔵 LOW | `untranslated` | Tiêu đề chưa được dịch sang tiếng Trung. **→ Gợi ý:** Điền大叔与黄花探街上的旧书页 - 全国 \| Deep Culture |
