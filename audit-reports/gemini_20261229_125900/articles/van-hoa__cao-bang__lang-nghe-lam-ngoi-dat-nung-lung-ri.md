# Báo cáo Audit Đa ngôn ngữ: Làng nghề làm ngói đất nung Lũng Rì - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:06:15
- **Tổng số lỗi phát hiện**: `8`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[12]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen Craft Village | 🟡 MEDIUM | `unnatural_phrasing` | Dư từ 'rèn' chưa được dịch hoặc chuyển tự tiếng Việt trong cụm tiếng Anh. **→ Gợi ý:** Phúc Sen Blacksmith Craft Village |
| **EN** | `/en/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp Village | 🟡 MEDIUM | `untranslated` | Từ 'hương' (incense) bị giữ nguyên tiếng Việt chưa dịch. **→ Gợi ý:** Phia Thắp Incense Village |
| **JA** | `/ja/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[12]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen伝統工芸村 | 🟡 MEDIUM | `unnatural_phrasing` | Từ 'rèn' giữ nguyên tiếng Việt trong bản tiếng Nhật. **→ Gợi ý:** フック・セン鍛冶村 |
| **JA** | `/ja/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🟡 MEDIUM | `untranslated` | Từ 'hương' giữ nguyên tiếng Việt chưa dịch sang tiếng Nhật. **→ Gợi ý:** フィア・タップ線香村 |
| **KO** | `/ko/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[12]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen 공예 마을 | 🟡 MEDIUM | `unnatural_phrasing` | Từ 'rèn' giữ nguyên tiếng Việt. **→ Gợi ý:** 푸옥센 대장간 공예 마을 |
| **KO** | `/ko/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp 마을 | 🟡 MEDIUM | `untranslated` | Từ 'hương' giữ nguyên tiếng Việt chưa dịch. **→ Gợi ý:** 피아탑 향 마을 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[12]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen工艺村 | 🟡 MEDIUM | `unnatural_phrasing` | Từ 'rèn' giữ nguyên tiếng Việt trong bản Trung. **→ Gợi ý:** 福森打铁村 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri` | `block[14]` | Làng hương Phia Thắp | hương Phia Thắp村 | 🟡 MEDIUM | `untranslated` | Từ 'hương' không được dịch sang tiếng Trung. **→ Gợi ý:** 帕塔香村 |
