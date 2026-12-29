# Báo cáo Audit Đa ngôn ngữ: Chùa Quảng Tế - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/chua-quang-te`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-quang-te
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:22
- **Tổng số lỗi phát hiện**: `4`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/chua-quang-te` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/chua-quang-te` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/chua-quang-te` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/chua-quang-te` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/chua-quang-te` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/chua-quang-te` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/chua-quang-te` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **ES** | `/es/van-hoa/an-giang/chua-quang-te` | `block[12]` | Vu Lan – Báo hiếu | Vu Lan – Día de la Gratitud Filial | 🔵 LOW | `cultural_term_error` | Nên giữ nguyên tên riêng 'Vu Lan' và có thể thêm chú thích nếu cần, không nên dịch thoát ý quá mức. **→ Gợi ý:** Vu Lan – Báo hiếu |
| **JA** | `/ja/van-hoa/an-giang/chua-quang-te` | `block[12]` | Vu Lan – Báo hiếu | 盂蘭盆会（報恩感謝） | 🔵 LOW | `cultural_term_error` | Thuật ngữ 'Vu Lan – Báo hiếu' nên được giữ nguyên hoặc dịch sát nghĩa hơn thay vì giải thích trong ngoặc. **→ Gợi ý:** Vu Lan – Báo hiếu |
| **KO** | `/ko/van-hoa/an-giang/chua-quang-te` | `block[12]` | Vu Lan – Báo hiếu | 우란분절 – 효도 보은 | 🔵 LOW | `cultural_term_error` | Thuật ngữ 'Vu Lan – Báo hiếu' là tên riêng của lễ hội, nên giữ nguyên hoặc dùng thuật ngữ phổ biến. **→ Gợi ý:** Vu Lan – Báo hiếu |
| **ZH** | `/zh/van-hoa/an-giang/chua-quang-te` | `block[12]` | Vu Lan – Báo hiếu | 盂兰——报孝 | 🔵 LOW | `cultural_term_error` | Thuật ngữ 'Vu Lan – Báo hiếu' nên được dịch là '盂兰盆节' (Lễ Vu Lan) để chính xác về văn hóa. **→ Gợi ý:** 盂兰盆节 |
