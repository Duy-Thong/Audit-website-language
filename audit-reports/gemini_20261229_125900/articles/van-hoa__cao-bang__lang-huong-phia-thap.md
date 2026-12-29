# Báo cáo Audit Đa ngôn ngữ: Làng hương Phia Thắp - Cao Bằng | Deep Culture

- **Route gốc**: `/van-hoa/cao-bang/lang-huong-phia-thap`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/cao-bang/lang-huong-phia-thap
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:05:35
- **Tổng số lỗi phát hiện**: `8`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/cao-bang/lang-huong-phia-thap` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/cao-bang/lang-huong-phia-thap` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/cao-bang/lang-huong-phia-thap` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/cao-bang/lang-huong-phia-thap` | 🟡 MEDIUM | 0 | 0 | 2 | 0 | **2** |
| **FR** (French (Français)) | `/fr/van-hoa/cao-bang/lang-huong-phia-thap` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/cao-bang/lang-huong-phia-thap` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/cao-bang/lang-huong-phia-thap` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/cao-bang/lang-huong-phia-thap` | `block[15]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen Craft Village | 🟡 MEDIUM | `unnatural_phrasing` | Cụm từ tiếng Việt bị giữ lại một phần chưa dịch hoàn toàn sang tiếng Anh. **→ Gợi ý:** Phuc Sen Blacksmith Village |
| **EN** | `/en/van-hoa/cao-bang/lang-huong-phia-thap` | `block[16]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì Craft Village | 🟡 MEDIUM | `unnatural_phrasing` | Cụm từ tiếng Việt chưa được dịch hoàn toàn sang tiếng Anh. **→ Gợi ý:** Lung Ri Terracotta Tile Making Village |
| **JA** | `/ja/van-hoa/cao-bang/lang-huong-phia-thap` | `block[15]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen伝統工芸村 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** フックセン村の鍛冶伝統工芸村 |
| **JA** | `/ja/van-hoa/cao-bang/lang-huong-phia-thap` | `block[16]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì伝統工芸村 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** ルングリー瓦作り伝統工芸村 |
| **KO** | `/ko/van-hoa/cao-bang/lang-huong-phia-thap` | `block[15]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen 공예 마을 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** 푸옥센 대장간 공예 마을 |
| **KO** | `/ko/van-hoa/cao-bang/lang-huong-phia-thap` | `block[16]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì 공예 마을 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** 룽리 테라코타 기와 제작 공예 마을 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-huong-phia-thap` | `block[15]` | Làng nghề rèn Phúc Sen | rèn Phúc Sen工艺村 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** 福森打铁村 |
| **ZH** | `/zh/van-hoa/cao-bang/lang-huong-phia-thap` | `block[16]` | Làng nghề làm ngói đất nung Lũng Rì | làm ngói đất nung Lũng Rì工艺村 | 🟡 MEDIUM | `unnatural_phrasing` | Còn sót tiếng Việt trong tên làng nghề. **→ Gợi ý:** 隆黎烧瓦村 |
