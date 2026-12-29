# Báo cáo Audit Đa ngôn ngữ: Tịnh Xá Ngọc Cẩm - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/tinh-xa-ngoc-cam`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/tinh-xa-ngoc-cam
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:09:20
- **Tổng số lỗi phát hiện**: `4`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/tinh-xa-ngoc-cam` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **ES** | `/es/van-hoa/da-nang/tinh-xa-ngoc-cam` | `full_article` | Đà Nẵng | Tịnh xá Ngọc Cẩm - Sala principal octagonal en el corazón de Hội An | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (8/10 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **JA** | `/ja/van-hoa/da-nang/tinh-xa-ngoc-cam` | `description` | Nằm trong khuôn viên rộng 5.000 m2, tịnh xá gây ấn... | 5,000平方メートルの敷地内にあり、三層の八角形本堂、24K金メッキの仏像群、旧市街の中心にある瞑想空間で印象 | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Nhật tự bịa thêm chi tiết không có trong bản gốc (như tượng Phật mạ vàng 24K). **→ Gợi ý:** 5,000平方メートルの敷地内にあり、精舎は... |
| **KO** | `/ko/van-hoa/da-nang/tinh-xa-ngoc-cam` | `description` | Nằm trong khuôn viên rộng 5.000 m2, tịnh xá gây ấn... | 5,000m² 부지 안에 자리한 이 사찰은 3층 팔각형 대웅전, 24K 금도금 불상 시스템, 그리고 옛 거리 중심부의 선원 | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Hàn tự thêm chi tiết tượng Phật mạ vàng 24K không có trong nguồn. **→ Gợi ý:** 5,000m² 부지 안에 자리한 이 사찰은... |
| **ZH** | `/zh/van-hoa/da-nang/tinh-xa-ngoc-cam` | `description` | Nằm trong khuôn viên rộng 5.000 m2, tịnh xá gây ấn... | 精舍占地5000平方米，以三层八角形正殿、24K镀金佛像系统及古城中心的禅静空间而令人印象深刻。 | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Trung tự thêm thông tin không có trong bản gốc tiếng Việt. **→ Gợi ý:** 精舍占地5000平方米... |
