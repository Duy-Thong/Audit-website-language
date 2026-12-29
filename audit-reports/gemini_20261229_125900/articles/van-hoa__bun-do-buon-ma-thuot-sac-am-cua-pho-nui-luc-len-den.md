# Báo cáo Audit Đa ngôn ngữ: Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Đắk Lắk | Deep Culture

- **Route gốc**: `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:04:11
- **Tổng số lỗi phát hiện**: `9`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🟡 MEDIUM | 0 | 0 | 3 | 0 | **3** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `full_article` | Đắk Lắk / | Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (28/29 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `full_article` | Đắk Lắk / | Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (28/29 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch ES). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang Spanish (Español). |
| **FR** | `/fr/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `full_article` | Đắk Lắk / | Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (28/29 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **KO** | `/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[29]` | Ở Buôn Ma Thuột, muốn ăn bún đỏ, người ta thường phải đợi đến xế chiều. | 부온마투옷에서는 붉은 국수를 먹으려면 보통 오후 늦게까지 기다려야 한다. | 🟡 MEDIUM | `mistranslated` | Dùng '붉은 국수' thay vì '붉은 분' đã dùng xuyên suốt bài. **→ Gợi ý:** 부온마투옷에서는 붉은 분을 먹으려면 보통 오후 늦게까지 기다려야 한다. |
| **KO** | `/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[30]` | Vốn là món ăn bình dân của người lao động làm đêm, bún đỏ dần trở thành thức quà quen thuộc của người dân phố núi. | 본래 야간 노동자들의 서민 음식이었던 붉은 국수는 어느새 산간 도시 주민들에게 익숙한 별미가 되었다. | 🟡 MEDIUM | `mistranslated` | Dùng '붉은 국수' không đồng nhất với thuật ngữ '붉은 분' trong bài. **→ Gợi ý:** 본래 야간 노동자들의 서민 음식이었던 붉은 분은 어느새 산간 도시 주민들에게 익숙한 별미가 되었다. |
| **KO** | `/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[31]` | Quây quần bên tô bún đỏ trong tiết trời se lạnh của phố núi | 산간 도시의 쌀쌀한 날씨 속에서 붉은 국수 한 그릇을 둘러싸고 둘러앉아 | 🟡 MEDIUM | `unnatural_phrasing` | Lỗi lặp từ và dịch chưa tự nhiên. **→ Gợi ý:** 산간 도시의 쌀쌀한 날씨 속에서 붉은 분 한 그릇을 둘러싸고 모여 앉아 |
| **JA** | `/ja/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[29]` | Ở Buôn Ma Thuột, muốn ăn bún đỏ, người ta thường phải đợi đến xế chiều. | Buôn Ma Thuộtでは、赤いブン（ブン・ドー）を食べたければ、たいてい午後遅くまで待たなければならない。 | 🔵 LOW | `unnatural_phrasing` | Giữ nguyên tên địa danh thay vì dịch nghĩa gượng gạo. **→ Gợi ý:** ブオンマトゥオットでは、赤いブンを食べたければ、たいてい午後遅くまで待たなければならない。 |
| **JA** | `/ja/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[30]` | Vốn là món ăn bình dân của người lao động làm đêm, bún đỏ dần trở thành thức quà quen thuộc của người dân phố núi. | もともとは夜働く労働者の庶民的な食べ物だったブン・ドーは、次第に山の街の人々にとって馴染みの味となっていった。 | 🔵 LOW | `unnatural_phrasing` | Dùng tên món không đồng nhất trong bài (bún đỏ / ブン・ドー). **→ Gợi ý:** もともとは夜働く労働者の庶民的な食べ物だった赤ブンは、次第に山の街の人々にとって馴染みの味となっていった。 |
| **ZH** | `/zh/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den` | `block[32]` | từ Tây Nguyên运来红木油调色 | 从Tây Nguyên运来红木油调色 | 🔵 LOW | `mistranslated` | Dầu hạt điều (dầu điều) dịch thành dầu gỗ đỏ (红木油) là chưa chính xác. **→ Gợi ý:** 从Tây Nguyên运来胭脂树籽油调色 |
