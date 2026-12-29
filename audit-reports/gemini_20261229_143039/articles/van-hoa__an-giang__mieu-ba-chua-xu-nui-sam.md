# Báo cáo Audit Đa ngôn ngữ: Miếu Bà Chúa Xứ Núi Sam - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:41:54
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | die Anrufung der Geister, die Rituale Túc yết – Xây chầu, die Hauptzeremonie und die Rückführung der Geister | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ truyền thống Việt Nam nên giữ nguyên tên gọi để đảm bảo tính chính xác văn hóa. **→ Gợi ý:** die Rituale Thỉnh sắc, Túc yết – Xây chầu, Chánh tế und Hồi sắc |
| **EN** | `/en/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | the Invocation of the Spirit Tablet, the Túc yết – Xây chầu ceremonies, the Chánh tế ceremony, and the Hồi sắc ceremony | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ nên được giữ nguyên hoặc giải thích thay vì dịch từng phần gây khó hiểu. **→ Gợi ý:** the Thỉnh sắc, Túc yết – Xây chầu, Chánh tế, and Hồi sắc ceremonies |
| **ES** | `/es/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | el Thỉnh sắc, el Túc yết – Xây chầu, el Chánh tế y el Hồi sắc | 🔵 LOW | `unnatural_phrasing` | Cần thống nhất cách trình bày các thuật ngữ nghi lễ trong câu. **→ Gợi ý:** los rituales Thỉnh sắc, Túc yết – Xây chầu, Chánh tế y Hồi sắc |
| **FR** | `/fr/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | l'invocation des esprits, les rites de Túc yết – Xây chầu, la grande cérémonie et le retour des esprits | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ truyền thống Việt Nam nên giữ nguyên tên gọi để đảm bảo tính chính xác văn hóa. **→ Gợi ý:** les rites de Thỉnh sắc, Túc yết – Xây chầu, Chánh tế et Hồi sắc |
| **JA** | `/ja/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | 勅命拝受、トゥック・イエット – サイ・チャウ、正祭、還御 | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ truyền thống Việt Nam nên giữ nguyên tên gọi để đảm bảo tính chính xác văn hóa. **→ Gợi ý:** Thỉnh sắc、Túc yết – Xây chầu、Chánh tế、Hồi sắcなどの伝統儀式 |
| **KO** | `/ko/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | 칙령 봉영, 축야 – 개장, 정제, 회칙 | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ truyền thống Việt Nam nên giữ nguyên tên gọi để đảm bảo tính chính xác văn hóa. **→ Gợi ý:** Thỉnh sắc, Túc yết – Xây chầu, Chánh tế, Hồi sắc 등 전통 의식 |
| **ZH** | `/zh/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam` | `block[11]` | Thỉnh sắc, Túc yết – Xây chầu, Chánh tế và Hồi sắc | 请敕、宿谒—起鼓、正祭和回敕 | 🔵 LOW | `unnatural_phrasing` | Các thuật ngữ nghi lễ truyền thống Việt Nam nên giữ nguyên tên gọi để đảm bảo tính chính xác văn hóa. **→ Gợi ý:** Thỉnh sắc、Túc yết – Xây chầu、Chánh tế、Hồi sắc等传统仪式 |
