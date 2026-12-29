# Báo cáo Audit Đa ngôn ngữ: Tây An Cổ Tự - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/tay-an-co-tu`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tay-an-co-tu
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:03:11
- **Tổng số lỗi phát hiện**: `2`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/tay-an-co-tu` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/tay-an-co-tu` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | Alte Pagode Tây An | heute das heutige Erscheinungsbild von Alte Pagode Tây An. | 🔵 LOW | `unnatural_phrasing` | Thiếu mạo từ tiếng Đức trước tên riêng khi lặp lại, câu văn trở nên gượng gạo. **→ Gợi ý:** das heutige Erscheinungsbild der Tây-An-Pagoda. |
| **ES** | `/es/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | Pagoda antigua de Tây An | la apariencia actual de Pagoda antigua de Tây An. | 🔵 LOW | `unnatural_phrasing` | Thiếu mạo từ xác định trước tên riêng trong tiếng Tây Ban Nha. **→ Gợi ý:** la apariencia actual de la Pagoda Antigua de Tây An. |
