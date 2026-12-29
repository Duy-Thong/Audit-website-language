# Báo cáo Audit Đa ngôn ngữ: Bản Che Căn - Điện Biên | Deep Culture

- **Route gốc**: `/van-hoa/dien-bien/ban-che-can`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-che-can
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:12:26
- **Tổng số lỗi phát hiện**: `15`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dien-bien/ban-che-can` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 3 | 0 | 0 | 0 | **3** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 3 | 0 | 0 | 0 | **3** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 3 | 1 | 0 | 0 | **4** |
| **FR** (French (Français)) | `/fr/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dien-bien/ban-che-can` | 🔴 CRITICAL | 3 | 0 | 0 | 0 | **3** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dien-bien/ban-che-can` | `full_article` | Điện Biên | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (9/12 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch DE). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang German (Deutsch). |
| **ES** | `/es/van-hoa/dien-bien/ban-che-can` | `block[15]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Puesto de Mando de la Campaña de Dien Bien Phu |
| **ES** | `/es/van-hoa/dien-bien/ban-che-can` | `block[16]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Monumento al Arrastre de Artillería |
| **ES** | `/es/van-hoa/dien-bien/ban-che-can` | `block[17]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Posición de Artillería de 105 mm |
| **FR** | `/fr/van-hoa/dien-bien/ban-che-can` | `full_article` | Điện Biên | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Phần lớn bài viết (9/12 đoạn dài) đang hiển thị nguyên văn tiếng Việt (fallback chưa có bản dịch FR). **→ Gợi ý:** Dịch toàn bộ nội dung bài viết sang French (Français). |
| **JA** | `/ja/van-hoa/dien-bien/ban-che-can` | `block[15]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Nhật. **→ Gợi ý:** ディエンビエンフー作戦司令部 |
| **JA** | `/ja/van-hoa/dien-bien/ban-che-can` | `block[16]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Nhật. **→ Gợi ý:** 大砲牽引記念碑 |
| **JA** | `/ja/van-hoa/dien-bien/ban-che-can` | `block[17]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Nhật. **→ Gợi ý:** 105mm砲陣地 |
| **KO** | `/ko/van-hoa/dien-bien/ban-che-can` | `block[15]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 디엔비엔푸 작전 사령부 |
| **KO** | `/ko/van-hoa/dien-bien/ban-che-can` | `block[16]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 대포 끌기 기념비 |
| **KO** | `/ko/van-hoa/dien-bien/ban-che-can` | `block[17]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 105mm 포 진지 |
| **ZH** | `/zh/van-hoa/dien-bien/ban-che-can` | `block[15]` | Sở chỉ huy Chiến dịch Điện Biên Phủ | Sở chỉ huy Chiến dịch Điện Biên Phủ | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Trung. **→ Gợi ý:** 奠边府战役指挥所 |
| **ZH** | `/zh/van-hoa/dien-bien/ban-che-can` | `block[16]` | Tượng đài Kéo Pháo | Tượng đài Kéo Pháo | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Trung. **→ Gợi ý:** 拉炮纪念碑 |
| **ZH** | `/zh/van-hoa/dien-bien/ban-che-can` | `block[17]` | Trận địa Pháo 105mm | Trận địa Pháo 105mm | 🔴 CRITICAL | `untranslated` | Còn nguyên câu tiếng Việt chưa được dịch sang tiếng Trung. **→ Gợi ý:** 105毫米炮阵地 |
| **ZH** | `/zh/van-hoa/dien-bien/ban-che-can` | `block[8]` | phần mái lợp khau cút đặc trưng | 独特的“考古”草屋顶 | 🟠 HIGH | `mistranslated` | Dịch sai từ 'khau cút' (mái nhà truyền thống Thái Đen) thành '考古' (khảo cổ) do lỗi dịch máy. **→ Gợi ý:** 拥有独特的khau cut草屋顶 |
