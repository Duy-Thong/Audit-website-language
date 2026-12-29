# Báo cáo Audit Đa ngôn ngữ: Thiền Viện Trúc Lâm An Giang - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/thien-vien-truc-lam-an-giang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/thien-vien-truc-lam-an-giang
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:07
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **JA** | `/ja/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | `block[8]` | xã Thoại Sơn | トアイソン社 | 🟠 HIGH | `mistranslated` | Trong ngữ cảnh hành chính Việt Nam, 'xã' là 'commune' (xã), không phải 'công ty' (社). **→ Gợi ý:** トアイソン村 |
| **KO** | `/ko/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | `block[6]` | xã Thoại Sơn | 토아이선사 | 🟠 HIGH | `mistranslated` | Trong ngữ cảnh hành chính Việt Nam, 'xã' là 'commune' (xã), không phải 'chùa' (사). **→ Gợi ý:** 토아이선 면 |
| **ZH** | `/zh/van-hoa/an-giang/thien-vien-truc-lam-an-giang` | `block[6]` | xã Thoại Sơn | 瑞山社 | 🟠 HIGH | `mistranslated` | Trong ngữ cảnh hành chính Việt Nam, 'xã' là đơn vị hành chính cấp xã, không nên dịch là '社' (công ty/tổ chức). **→ Gợi ý:** 瑞山乡 |
