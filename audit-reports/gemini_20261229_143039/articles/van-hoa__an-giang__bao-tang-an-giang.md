# Báo cáo Audit Đa ngôn ngữ: Bảo tàng An Giang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/bao-tang-an-giang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/bao-tang-an-giang
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:40:13
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/bao-tang-an-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/bao-tang-an-giang` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/an-giang/bao-tang-an-giang` | `block[2]` | Bảo tàng | Museen | 🔵 LOW | `unnatural_phrasing` | Dùng số nhiều 'Museen' không phù hợp cho nhãn đơn lẻ. **→ Gợi ý:** Museum |
| **EN** | `/en/van-hoa/an-giang/bao-tang-an-giang` | `block[2]` | Bảo tàng | Museums | 🔵 LOW | `unnatural_phrasing` | Từ 'Museums' ở dạng số nhiều không phù hợp với ngữ cảnh tiêu đề danh mục hoặc nhãn đơn lẻ. **→ Gợi ý:** Museum |
| **ES** | `/es/van-hoa/an-giang/bao-tang-an-giang` | `block[2]` | Bảo tàng | Museos | 🔵 LOW | `unnatural_phrasing` | Dùng số nhiều 'Museos' không phù hợp cho nhãn đơn lẻ. **→ Gợi ý:** Museo |
| **FR** | `/fr/van-hoa/an-giang/bao-tang-an-giang` | `block[2]` | Bảo tàng | Musées | 🔵 LOW | `unnatural_phrasing` | Dùng số nhiều 'Musées' không phù hợp cho nhãn đơn lẻ. **→ Gợi ý:** Musée |
| **JA** | `/ja/van-hoa/an-giang/bao-tang-an-giang` | `block[1]` | An Giang | アンザン省 | 🔵 LOW | `unnatural_phrasing` | Trong các block trước đó đã dùng 'アンザン' (An Giang), việc thêm '省' (tỉnh) vào block 1 gây thiếu nhất quán. **→ Gợi ý:** アンザン |
| **KO** | `/ko/van-hoa/an-giang/bao-tang-an-giang` | `block[12]` | Khám phá thêm về An Giang | 안장 더 알아보기 | 🔵 LOW | `unnatural_phrasing` | Lỗi font/ký tự lạ (U+110B) xuất hiện ở đầu từ. **→ Gợi ý:** 안장 더 알아보기 |
| **KO** | `/ko/van-hoa/an-giang/bao-tang-an-giang` | `block[1]` | An Giang | 안장 | 🔵 LOW | `unnatural_phrasing` | Lỗi font/ký tự lạ (U+110B) xuất hiện ở đầu từ, cần chuẩn hóa lại. **→ Gợi ý:** 안장 |
