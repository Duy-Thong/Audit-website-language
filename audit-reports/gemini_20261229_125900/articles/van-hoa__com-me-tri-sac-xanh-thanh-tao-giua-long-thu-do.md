# Báo cáo Audit Đa ngôn ngữ: Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hà Nội | Deep Culture

- **Route gốc**: `/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:06:39
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `full_article` | Hà Nội / | Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (21/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `full_article` | Hà Nội / | Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (21/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `full_article` | Hà Nội / | Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (21/22 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **ZH** | `/zh/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `title` | Cốm Mễ Trì | 麊池绿米糕 | 🟡 MEDIUM | `mistranslated` | Mễ Trì dịch thành 麊池 và Cốm dịch thành 绿米糕 không chính xác, Cốm nên là 米池绿米. **→ Gợi ý:** 米池绿米——首都中心的清雅翠色 - 河内 \| Deep Culture |
| **JA** | `/ja/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `block[22]` | Mễ Trì | ミーチー | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm Mễ Trì chưa đồng nhất trong bài (chỗ là メチー, chỗ là ミーチー). **→ Gợi ý:** 現代的生活の中で、メチーの職人家庭は今なお... |
| **JA** | `/ja/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `title` | Cốm Mễ Trì | コム・メー・チー | 🔵 LOW | `unnatural_phrasing` | Tên riêng Mễ Trì nên chuyển tự gọn là Me Tri hoặc Mễ Trì thay vì thêm dấu gạch ngang rườm rà. **→ Gợi ý:** コム・メチー - 首都の中心に漂う優雅な緑 - ハノイ \| Deep Culture |
| **KO** | `/ko/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do` | `block[22]` | Mễ Trì | 미찌 | 🔵 LOW | `unnatural_phrasing` | Cách phiên âm Mễ Trì không đồng nhất (đoạn đầu dùng 메찌, đoạn sau dùng 미찌). **→ Gợi ý:** 현대 생활 속에서 메찌의 장인 가문들은 여전히... |
