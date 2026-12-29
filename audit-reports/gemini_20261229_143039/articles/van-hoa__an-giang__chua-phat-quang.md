# Báo cáo Audit Đa ngôn ngữ: Chùa Phật Quang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-phat-quang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phat-quang
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:12
- **Tổng số lỗi phát hiện**: `4`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-phat-quang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-phat-quang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-phat-quang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-phat-quang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-phat-quang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-phat-quang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-phat-quang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **JA** | `/ja/van-hoa/an-giang/chua-phat-quang` | `block[5]` | Bắc tông | 北宗 | 🟠 HIGH | `cultural_term_error` | Thuật ngữ Phật giáo Việt Nam thường dùng 'Bắc tông' (Mahayana), dịch sang tiếng Nhật nên dùng '大乗仏教' (Đại thừa Phật giáo) để chính xác hơn. **→ Gợi ý:** 仏光寺 – トアイソン地方の大乗仏教の地 |
| **KO** | `/ko/van-hoa/an-giang/chua-phat-quang` | `block[5]` | Bắc tông | 북종 | 🟠 HIGH | `cultural_term_error` | Trong tiếng Hàn, 'Bắc tông' không phải thuật ngữ phổ biến cho Mahayana, nên dùng '대승불교' (Đại thừa Phật giáo). **→ Gợi ý:** 팟꽝 사원 – 토아이선 지역의 대승불교 사찰 |
| **ZH** | `/zh/van-hoa/an-giang/chua-phat-quang` | `block[5]` | Bắc tông | 北宗 | 🟠 HIGH | `cultural_term_error` | Trong ngữ cảnh Phật giáo, 'Bắc tông' nên dịch là '大乘佛教' (Đại thừa Phật giáo) để người đọc Trung Quốc hiểu đúng. **→ Gợi ý:** 佛光寺——瑞山地区大乘佛教圣地 |
| **ES** | `/es/van-hoa/an-giang/chua-phat-quang` | `block[5]` | Bắc tông | budismo Mahayana | 🔵 LOW | `unnatural_phrasing` | Cụm 'Un rincón del budismo Mahayana' hơi gượng, nên dùng 'Un templo del budismo Mahayana'. **→ Gợi ý:** Pagoda Phật Quang – Un templo del budismo Mahayana en la región de Thoại Sơn |
