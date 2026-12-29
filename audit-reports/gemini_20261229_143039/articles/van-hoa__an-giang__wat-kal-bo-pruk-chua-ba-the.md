# Báo cáo Audit Đa ngôn ngữ: Wat Kal Bo Pruk (Chùa Ba Thê) - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:39
- **Tổng số lỗi phát hiện**: `6`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[8]` | vách tranh | Wänden aus bemalter Leinwand | 🟡 MEDIUM | `mistranslated` | Vách tranh là vách làm bằng cỏ tranh, không phải vải canvas/leinwand. **→ Gợi ý:** Wänden aus Stroh |
| **ES** | `/es/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[8]` | vách tranh | paredes de esteras | 🟡 MEDIUM | `mistranslated` | Vách tranh là vách làm bằng cỏ tranh, không phải chiếu (esteras). **→ Gợi ý:** paredes de paja |
| **FR** | `/fr/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[8]` | vách tranh | cloisons en toile | 🟡 MEDIUM | `mistranslated` | Vách tranh là vách làm bằng cỏ tranh, không phải vải (toile). **→ Gợi ý:** cloisons en chaume |
| **DE** | `/de/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[16]` | Chùa Pháp Hoa | Chùa Pháp Hoa | 🔵 LOW | `untranslated` | Nên dịch từ 'Chùa' sang tiếng Đức để đồng nhất với các mục khác. **→ Gợi ý:** Pháp-Hoa-Pagode |
| **ES** | `/es/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[16]` | Chùa Pháp Hoa | Chùa Pháp Hoa | 🔵 LOW | `untranslated` | Nên dịch từ 'Chùa' sang tiếng Tây Ban Nha để đồng nhất với các mục khác. **→ Gợi ý:** Pagoda Pháp Hoa |
| **FR** | `/fr/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the` | `block[16]` | Chùa Pháp Hoa | Chùa Pháp Hoa | 🔵 LOW | `untranslated` | Nên dịch từ 'Chùa' sang tiếng Pháp để đồng nhất với các mục khác. **→ Gợi ý:** Pagode Pháp Hoa |
