# Báo cáo Audit Đa ngôn ngữ: Chùa Nam Sơn - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/chua-nam-son`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-nam-son
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:07:48
- **Tổng số lỗi phát hiện**: `9`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/chua-nam-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/chua-nam-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/chua-nam-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/chua-nam-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/chua-nam-son` | 🔵 LOW | 0 | 0 | 0 | 4 | **4** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/chua-nam-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/chua-nam-son` | 🔵 LOW | 0 | 0 | 0 | 4 | **4** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/chua-nam-son` | `full_article` | Đà Nẵng | Pagode Nam Sơn Đà Nẵng – Eine östliche Pagode am Ufer des Cẩm Lệ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (7/10 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/da-nang/chua-nam-son` | `block[15]` | Chùa Phổ Quang | Chùa Phổ Quang | 🔵 LOW | `untranslated` | Chưa dịch từ 'Chùa' sang tiếng Tây Ban Nha. **→ Gợi ý:** Pagoda Phổ Quang |
| **ES** | `/es/van-hoa/da-nang/chua-nam-son` | `block[16]` | Chùa Quán Thế Âm | Chùa Quán Thế Âm | 🔵 LOW | `untranslated` | Chưa dịch từ 'Chùa' sang tiếng Tây Ban Nha. **→ Gợi ý:** Pagoda Quán Thế Âm |
| **ES** | `/es/van-hoa/da-nang/chua-nam-son` | `block[17]` | Động Quan Âm | Động Quan Âm | 🔵 LOW | `untranslated` | Chưa dịch từ 'Động' sang tiếng Tây Ban Nha. **→ Gợi ý:** Cueva Quan Âm |
| **ES** | `/es/van-hoa/da-nang/chua-nam-son` | `block[20]` | Chùa Từ Tâm | Pagoda Từ Tâm | 🔵 LOW | `untranslated` | Giữ nguyên tiền tố tiếng Việt. **→ Gợi ý:** Pagoda Từ Tâm |
| **FR** | `/fr/van-hoa/da-nang/chua-nam-son` | `block[15]` | Chùa Phổ Quang | Chùa Phổ Quang | 🔵 LOW | `untranslated` | Tên chùa tiếng Việt chưa được Việt hóa hoặc giữ nguyên đồng bộ với các mục khác trong tiếng Pháp. **→ Gợi ý:** Pagode Phổ Quang |
| **FR** | `/fr/van-hoa/da-nang/chua-nam-son` | `block[16]` | Chùa Quán Thế Âm | Chùa Quán Thế Âm | 🔵 LOW | `untranslated` | Chưa dịch tiền tố 'Chùa' sang tiếng Pháp. **→ Gợi ý:** Pagode Quán Thế Âm |
| **FR** | `/fr/van-hoa/da-nang/chua-nam-son` | `block[17]` | Động Quan Âm | Động Quan Âm | 🔵 LOW | `untranslated` | Chưa dịch từ 'Động' sang tiếng Pháp. **→ Gợi ý:** Grotte Quan Âm |
| **FR** | `/fr/van-hoa/da-nang/chua-nam-son` | `block[20]` | Chùa Từ Tâm | Pagode Từ Tâm | 🔵 LOW | `untranslated` | Thuật ngữ chùa lặp lại nguyên văn tiếng Việt. **→ Gợi ý:** Pagode Từ Tâm |
