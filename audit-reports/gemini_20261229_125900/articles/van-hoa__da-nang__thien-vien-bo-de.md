# Báo cáo Audit Đa ngôn ngữ: Thiền Viện Bồ Đề - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/thien-vien-bo-de`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/thien-vien-bo-de
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:09:14
- **Tổng số lỗi phát hiện**: `3`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/thien-vien-bo-de` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/thien-vien-bo-de` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/thien-vien-bo-de` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/thien-vien-bo-de` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/thien-vien-bo-de` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/thien-vien-bo-de` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/thien-vien-bo-de` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/thien-vien-bo-de` | `full_article` | Đà Nẵng | Bồ Đề Meditationskloster – Der Turm der zehntausend Buddhas im Herzen von Hòa Khánh, Đà Nẵng | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (7/10 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **EN** | `/en/van-hoa/da-nang/thien-vien-bo-de` | `full_article` | Đà Nẵng | Bồ Đề Zen Monastery - The Tower of Ten Thousand Buddhas in the heart of Hòa Khánh, Đà Nẵng | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (7/9 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch EN). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang English. |
| **FR** | `/fr/van-hoa/da-nang/thien-vien-bo-de` | `full_article` | Đà Nẵng | Thiền viện Bồ Đề - La tour aux dix mille Bouddhas au cœur de Hòa Khánh, Đà Nẵng | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (7/10 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
