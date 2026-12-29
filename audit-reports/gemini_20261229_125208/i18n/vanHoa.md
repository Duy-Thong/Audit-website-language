# Báo cáo Audit Giao diện UI (i18n): `vanHoa`

- **Nhóm key**: `vanHoa` (`162` keys)
- **Route áp dụng**: `/van-hoa`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 12:52:20 +07
- **Tổng số lỗi phát hiện**: `1`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa` | `data/i18n/en.json` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa` | `data/i18n/ja.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa` | `data/i18n/ko.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa` | `data/i18n/zh.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa` | `data/i18n/fr.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa` | `data/i18n/de.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa` | `data/i18n/es.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa` | `vanHoa.seo.countPrefixWithTotal` | Khám phá {count} địa điểm | Explore {count} places of | 🔴 CRITICAL | `truncated_or_broken` | Thêm từ 'of' ở cuối làm sai cú pháp placeholder và nghĩa. **→ Gợi ý:** Explore {count} places |
