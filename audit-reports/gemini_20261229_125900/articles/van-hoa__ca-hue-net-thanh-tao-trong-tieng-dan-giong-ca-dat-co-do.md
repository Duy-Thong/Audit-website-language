# Báo cáo Audit Đa ngôn ngữ: Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - Huế | Deep Culture

- **Route gốc**: `/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:16
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | `block[17]` | Nếu trước kia, tiếng đàn, giọng ca thường ngân lên trong những không gian thính phòng ấm cúng | erklangen Saitenspiel und Gesang einst in den behaglichen Räumen der Kammermusik | 🟡 MEDIUM | `truncated_or_broken` | Câu tiếng Đức bị cụt phần mở đầu 'Wenn' (Nếu), dẫn đến lỗi ngữ pháp. **→ Gợi ý:** Wenn einst Saitenspiel und Gesang in den behaglichen Räumen der Kammermusik erklangen, so ist... |
| **ES** | `/es/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | `block[8]` | cùng những bản nhạc thuộc hệ thống Mười bài ngự. | junto con obras pertenecientes al sistema de las Diez piezas reales. | 🔵 LOW | `cultural_term_error` | Tên hệ thống 'Mười bài ngự' nên được giữ nguyên bản tiếng Việt hoặc phiên âm thay vì dịch nghĩa 'Diez piezas reales'. **→ Gợi ý:** junto con obras pertenecientes al sistema de Mười bài ngự. |
| **FR** | `/fr/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do` | `block[8]` | cùng những bản nhạc thuộc hệ thống Mười bài ngự. | ainsi que des pièces appartenant au système des Mười bài ngự. | 🔵 LOW | `cultural_term_error` | Giữ nguyên 'Mười bài ngự' thay vì dịch thoát ý để đảm bảo tính chính xác thuật ngữ di sản. **→ Gợi ý:** ainsi que des pièces appartenant au système des Mười bài ngự. |
