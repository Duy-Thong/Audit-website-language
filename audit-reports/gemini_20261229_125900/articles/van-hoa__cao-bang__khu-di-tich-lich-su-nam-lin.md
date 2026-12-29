# Báo cáo Audit Đa ngôn ngữ: Khu di tích lịch sử Nặm Lìn - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:05:29
- **Tổng số lỗi phát hiện**: `14`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🟠 HIGH | 0 | 1 | 1 | 1 | **3** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **KO** | `/ko/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[22]` | Làng Làm Giấy Bản Dìa Trên | 라오까이 디아트렌 전통 종이 마을 | 🟠 HIGH | `mistranslated` | Dịch nhầm địa danh Cao Bằng thành Lào Cai **→ Gợi ý:** 디아쩬 전통 종이 마을 |
| **JA** | `/ja/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[17]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | 🟡 MEDIUM | `untranslated` | Đoạn tên di tích chưa được dịch sang tiếng Nhật **→ Gợi ý:** トンチュップ虐殺遺跡 |
| **KO** | `/ko/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[17]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | 🟡 MEDIUM | `untranslated` | Đoạn tên di tích chưa được dịch sang tiếng Hàn **→ Gợi ý:** 통춥 학살 유적지 |
| **ZH** | `/zh/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[17]` | Di tích thảm sát Tổng Chúp | Di tích thảm sát Tổng Chúp | 🟡 MEDIUM | `untranslated` | Đoạn tên di tích chưa được dịch sang tiếng Trung **→ Gợi ý:** 总祝大屠杀遗址 |
| **DE** | `/de/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Bảo Tàng Tỉnh Cao Bằng | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Đức **→ Gợi ý:** Provinzmuseum Cao Bang |
| **DE** | `/de/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[16]` | Đền Kỳ Sầm | Đền Kỳ Sầm | 🔵 LOW | `untranslated` | Tên đền chưa được dịch nghĩa phần 'Đền' **→ Gợi ý:** Kỳ-Sầm-Tempel |
| **EN** | `/en/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Tỉnh Cao Bằng Museum | 🔵 LOW | `untranslated` | Tên riêng bảo tàng bị trộn lẫn tiếng Việt và tiếng Anh chưa đồng bộ **→ Gợi ý:** Cao Bang Provincial Museum |
| **ES** | `/es/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Bảo Tàng Tỉnh Cao Bằng | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Tây Ban Nha **→ Gợi ý:** Museo de la Provincia de Cao Bang |
| **ES** | `/es/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[16]` | Đền Kỳ Sầm | Đền Kỳ Sầm | 🔵 LOW | `untranslated` | Tên đền chưa được dịch nghĩa phần 'Đền' **→ Gợi ý:** Templo Kỳ Sầm |
| **FR** | `/fr/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Bảo Tàng Tỉnh Cao Bằng | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Pháp **→ Gợi ý:** Musée de la province de Cao Bang |
| **FR** | `/fr/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[16]` | Đền Kỳ Sầm | Đền Kỳ Sầm | 🔵 LOW | `untranslated` | Tên đền chưa được dịch nghĩa phần 'Đền' **→ Gợi ý:** Temple de Kỳ Sầm |
| **JA** | `/ja/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Tỉnh Cao Bằng博物館 | 🔵 LOW | `untranslated` | Chưa dịch phần 'Tỉnh Cao Bằng' sang tiếng Nhật **→ Gợi ý:** カオバン省博物館 |
| **KO** | `/ko/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Tỉnh Cao Bằng 박물관 | 🔵 LOW | `untranslated` | Chưa dịch phần 'Tỉnh Cao Bằng' sang tiếng Hàn **→ Gợi ý:** 까오방성 박물관 |
| **ZH** | `/zh/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin` | `block[15]` | Bảo Tàng Tỉnh Cao Bằng | Tỉnh Cao Bằng博物馆 | 🔵 LOW | `untranslated` | Chưa dịch phần 'Tỉnh Cao Bằng' sang tiếng Trung **→ Gợi ý:** 高平省博物馆 |
