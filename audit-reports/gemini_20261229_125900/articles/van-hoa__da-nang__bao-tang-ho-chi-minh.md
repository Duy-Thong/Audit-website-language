# Báo cáo Audit Đa ngôn ngữ: Bảo tàng Hồ Chí Minh - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/bao-tang-ho-chi-minh`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/bao-tang-ho-chi-minh
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:07:00
- **Tổng số lỗi phát hiện**: `2`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/bao-tang-ho-chi-minh` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/bao-tang-ho-chi-minh` | `block[12]` | Không gian trưng bày trong nhà cảm của quân dân Khu 5 đối với Bác cũng như sự quan tâm của Người dành cho đồng bào, chiến sĩ tại khu vực này. Nguồn của Khu Di tích Chủ tịch Hồ Chí Minh tại Phủ Chủ gồm 4 phòng với diện t… | Der Ausstellungsraum im Gebäude der Zuneigung der Armee und Bevölkerung des Militärbezirks 5 zu Onkel Hồ sowie der Fürsorge... | 🟠 HIGH | `mistranslated` | Câu dịch tiếng Đức bị cụt và vỡ cấu trúc ngữ pháp do dịch lỗi phần đầu đoạn. **→ Gợi ý:** Der Ausstellungsraum im Inneren spiegelt die Zuneigung von Armee und Bevölkerung des Militärbezirks 5 zu Onkel Hồ sowie seine Fürsorge wider. Die vom Präsident-Ho-Chi-Minh-Gedenkstättengelände im Prä… |
| **ES** | `/es/van-hoa/da-nang/bao-tang-ho-chi-minh` | `block[13]` | được sử dụng để bí mật vận chuyển tài liệu cho cán bộ hoạt động cách mạng trong thành phố | utilizado para transportar secretamente documentos para los cuadros que operaban en la revolución dentro de la ciudad | 🔵 LOW | `unnatural_phrasing` | Cụm từ 'que operaban en la revolución' diễn đạt chưa tự nhiên bằng 'que operaban clandestinamente'. **→ Gợi ý:** utilizado para transportar secretamente documentos para los cuadros que operaban en la ciudad |
