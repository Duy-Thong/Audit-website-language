# Báo cáo Audit Đa ngôn ngữ: Bản Văn hóa Du lịch Phiêng Lơi - Điện Biên | Deep Culture

- **Route gốc**: `/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:12:57
- **Tổng số lỗi phát hiện**: `2`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟠 HIGH | 0 | 1 | 1 | 0 | **2** |
| **FR** (French (Français)) | `/fr/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **ZH** | `/zh/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | `block[9]` | pa pỉnh tộp | 烤鱼 | 🟠 HIGH | `mistranslated` | Món 'pa pỉnh tộp' (cá suối nướng gập) bị dịch chung chung thành '烤鱼' (cá nướng), mất đi nét đặc trưng ẩm thực Thái. **→ Gợi ý:** 巴扁托（特色烤鱼） |
| **ZH** | `/zh/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi` | `block[25]` | Tượng đài Kéo Pháo | 拉炮纪念碑 | 🟡 MEDIUM | `unnatural_phrasing` | Dịch 'Kéo Pháo' thành '拉炮' nghe không tự nhiên trong ngữ cảnh lịch sử quân sự. **→ Gợi ý:** 拉炮纪念碑 |
