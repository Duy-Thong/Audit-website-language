# Báo cáo Audit Đa ngôn ngữ: Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn - Hà Tĩnh, Quảng Trị | Deep Culture

- **Route gốc**: `/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:11:45
- **Tổng số lỗi phát hiện**: `8`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🟡 MEDIUM | 0 | 0 | 2 | 3 | **5** |
| **FR** (French (Français)) | `/fr/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `full_article` | Hà Tĩnh, Quảng Trị / | Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (42/44 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `full_article` | Hà Tĩnh, Quảng Trị / | Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (42/45 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `full_article` | Hà Tĩnh, Quảng Trị / | Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (42/44 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **ZH** | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `block[24]` | 23 hộ người Rục và Sách ở các bản Ón, Yên Hợp và Mò O Ồ Ồ | Ón、Yên Hợp和Mò O Ồ Ồ等村的23户卢克族和沙族家庭 | 🟡 MEDIUM | `mistranslated` | Dịch sai tên tộc người 'Rục' thành '卢克族', cần giữ nguyên hoặc chuyển tự đúng là 'Rục族'. **→ Gợi ý:** Ón、Yên Hợp和Mò O Ồ Ồ等村的23户Rục族和Sách族家庭 |
| **ZH** | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `block[31]` | người Sách, Rục, Mày và Mã Liềng có lối hát cà tưm , cà lềnh | 沙族、卢克族、Mày族和Mã Liềng族有 cà tưm 、 cà lềnh 唱法 | 🟡 MEDIUM | `mistranslated` | Dịch sai tên dân tộc 'Sách', 'Rục' thành '沙族', '卢克族'. **→ Gợi ý:** Sách族、Rục族、Mày族和Mã Liềng族有 cà tưm 、 cà lềnh 唱法 |
| **ZH** | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `block[23]` | Nét đặc trưng trong kiến trúc nhà sàn của người Arem là đôi khau cút ở hai đầu nóc nhà. | 阿楞人干栏式建筑的一个特点是屋脊两端的 khau cút . | 🔵 LOW | `unnatural_phrasing` | Chưa dịch thoát ý từ 'nhà sàn' thành '干栏式', nên dùng '高脚屋' cho đồng nhất với các đoạn khác. **→ Gợi ý:** 阿楞人高脚屋建筑的一个特点是屋脊两端的 khau cút . |
| **ZH** | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `block[23]` | không gian cư trú của nhóm Arem | 阿楞人居住空间中的独特之处 | 🔵 LOW | `unnatural_phrasing` | Dịch chưa sát nghĩa gốc 'không gian cư trú', nên dịch chuẩn hơn. **→ Gợi ý:** 阿楞群体的居住空间 |
| **ZH** | `/zh/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son` | `block[31]` | người Arem có làn điệu dân ca y chim cu păng | 阿楞人则有 y chim cu păng 民歌调 | 🔵 LOW | `unnatural_phrasing` | Nên dùng từ 'Arem' thay vì '阿楞' để đồng nhất toàn bài. **→ Gợi ý:** Arem群体则有 y chim cu păng 民歌调 |
