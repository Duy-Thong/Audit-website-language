# Báo cáo Audit Đa ngôn ngữ: Chùa Linh Ứng - Bãi Bụt - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/chua-linh-ung-bai-but`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-linh-ung-bai-but
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:07:14
- **Tổng số lỗi phát hiện**: `4`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/chua-linh-ung-bai-but` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/chua-linh-ung-bai-but` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/chua-linh-ung-bai-but` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/chua-linh-ung-bai-but` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/chua-linh-ung-bai-but` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/chua-linh-ung-bai-but` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/chua-linh-ung-bai-but` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/chua-linh-ung-bai-but` | `full_article` | Đà Nẵng | Bảo tàng Mỹ thuật Đà Nẵng | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (10/14 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **FR** | `/fr/van-hoa/da-nang/chua-linh-ung-bai-but` | `block[5]` | Chùa Linh Ứng Bãi Bụt - ngôi chùa tựa núi hướng biển trên bán đảo Sơn Trà, Đà Nẵng | Pagode Linh Ứng Bãi Bụt - le pagode adossé à la montagne et tourné vers la mer sur la péninsule de Sơn Trà, Đà Nẵng | 🔵 LOW | `unnatural_phrasing` | Dùng sai mạo từ 'le' cho danh từ pagode (giống cái). **→ Gợi ý:** Pagode Linh Ứng Bãi Bụt - la pagode adossée à la montagne et tournée vers la mer sur la péninsule de Sơn Trà, Đà Nẵng |
| **FR** | `/fr/van-hoa/da-nang/chua-linh-ung-bai-but` | `block[6]` | Chùa Linh Ứng Bãi Bụt (hay còn gọi là Chùa Linh Ứng Sơn Trà) | le pagode Linh Ứng Bãi Bụt (également appelé pagode Linh Ứng Sơn Trà) | 🔵 LOW | `unnatural_phrasing` | Sai giống từ (le pagode -> la pagode). **→ Gợi ý:** la pagode Linh Ứng Bãi Bụt (également appelée pagode Linh Ứng Sơn Trà) |
| **FR** | `/fr/van-hoa/da-nang/chua-linh-ung-bai-but` | `description` | Chùa Linh Ứng Bãi Bụt tọa lạc trên bán đảo Sơn Trà, là ngôi đại tự quy mô lớn nhất thành phố Đà Nẵng khởi dựng năm 2004. Chùa nổi danh toàn cầu với pho... | Le pagode Linh Ứng Bãi Bụt est situé sur la péninsule de Sơn Trà ; c'est le grand temple de plus grande envergure de la ville de Đà Nẵng, fondé en 2004. Le... | 🔵 LOW | `unnatural_phrasing` | Sai giống từ (pagode là danh từ giống cái trong tiếng Pháp, phải dùng 'La' thay vì 'Le'). **→ Gợi ý:** La pagode Linh Ứng Bãi Bụt est située sur la péninsule de Sơn Trà ; c'est le grand temple de plus grande envergure de la ville de Đà Nẵng, fondé en 2004. Le... |
