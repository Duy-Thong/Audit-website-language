# Báo cáo Audit Đa ngôn ngữ: Làng nghề rèn Phúc Sen - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/lang-nghe-ren-phuc-sen`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/lang-nghe-ren-phuc-sen
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:06:29
- **Tổng số lỗi phát hiện**: `8`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[13]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì Craft Village | 🟡 MEDIUM | `untranslated` | Cụm tiếng Việt 'Làng nghề' bị bỏ sót chưa dịch ở đầu câu. **→ Gợi ý:** Lung Ri Terracotta Tile Craft Village |
| **EN** | `/en/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[15]` | Làng hương Phia Thắp | hương Phia Thắp Village | 🟡 MEDIUM | `untranslated` | Thiếu từ 'Village' hoặc dịch chưa hoàn chỉnh từ 'Làng'. **→ Gợi ý:** Phia Thap Incense Village |
| **JA** | `/ja/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[13]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì伝統工芸村 | 🟡 MEDIUM | `untranslated` | Còn sót cụm tiếng Việt chưa dịch trong tên làng nghề. **→ Gợi ý:** ルング・リー・テラコッタ瓦製造伝統工芸村 |
| **JA** | `/ja/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[15]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🟡 MEDIUM | `untranslated` | Từ 'hương' chưa được dịch sang tiếng Nhật. **→ Gợi ý:** フィアタップ線香村 |
| **KO** | `/ko/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[13]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì 공예 마을 | 🟡 MEDIUM | `untranslated` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** 룽리 테라코타 기와 공예 마을 |
| **KO** | `/ko/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[15]` | Làng hương Phia Thắp | hương Phia Thắp 마을 | 🟡 MEDIUM | `untranslated` | Từ 'hương' chưa được dịch nghĩa. **→ Gợi ý:** 피아탑 향 마을 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[13]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì工艺村 | 🟡 MEDIUM | `untranslated` | Vẫn còn nguyên cụm tiếng Việt chưa dịch. **→ Gợi ý:** 隆里烧瓦手工艺村 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-nghe-ren-phuc-sen` | `block[15]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🟡 MEDIUM | `untranslated` | Từ 'hương' chưa được dịch sang tiếng Trung. **→ Gợi ý:** 班塔香村 |
