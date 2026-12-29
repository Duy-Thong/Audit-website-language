# Báo cáo Audit Đa ngôn ngữ: Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Toàn quốc | Deep Culture

- **Route gốc**: `/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:19
- **Tổng số lỗi phát hiện**: `1`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **FR** | `/fr/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet` | `block[11]` | Tiếng đàn trầm, kết hợp với nhịp phách tạo nên đặc trưng âm nhạc của ca trù.để đệ | Le son grave de l'instrument, combiné au rythme des phách, confère au ca trù sa caractéristique musicale.để đệ | 🟡 MEDIUM | `truncated_or_broken` | Còn sót cụm tiếng Việt lỗi 'để đệ' ở cuối câu tiếng Pháp. **→ Gợi ý:** Le son grave de l'instrument, combiné au rythme des phách, confère au ca trù sa caractéristique musicale. |
