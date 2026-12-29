# Báo cáo Audit Đa ngôn ngữ: Bảo tàng Chiến thắng - Điện Biên | Deep Culture

- **Route gốc**: `/van-hoa/dien-bien/bao-tang-chien-thang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/bao-tang-chien-thang
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:13:05
- **Tổng số lỗi phát hiện**: `19`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dien-bien/bao-tang-chien-thang` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dien-bien/bao-tang-chien-thang` | 🟡 MEDIUM | 0 | 0 | 1 | 3 | **4** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dien-bien/bao-tang-chien-thang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dien-bien/bao-tang-chien-thang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **FR** (French (Français)) | `/fr/van-hoa/dien-bien/bao-tang-chien-thang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dien-bien/bao-tang-chien-thang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dien-bien/bao-tang-chien-thang` | 🔵 LOW | 0 | 0 | 0 | 3 | **3** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **JA** | `/ja/van-hoa/dien-bien/bao-tang-chien-thang` | `block[8]` | chiếc mũ lưới ngụy trang | camouflage net 帽子 | 🟡 MEDIUM | `unnatural_phrasing` | Dùng lẫn lộn tiếng Anh và tiếng Nhật trong cụm từ. **→ Gợi ý:** 偽装網の帽子 |
| **DE** | `/de/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Đức. **→ Gợi ý:** Märtyrerfriedhof |
| **DE** | `/de/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Đức. **→ Gợi ý:** Hügel A1 |
| **DE** | `/de/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Đức. **→ Gợi ý:** Kommando-Bunker der Stützpunktgruppe Điện Biên Phủ |
| **ES** | `/es/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Cementerio de los Mártires |
| **ES** | `/es/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Colina A1 |
| **ES** | `/es/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Tây Ban Nha. **→ Gợi ý:** Búnker de mando del grupo de puntos fuertes de Điện Biên Phủ |
| **FR** | `/fr/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Cimetière des Martyrs |
| **FR** | `/fr/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Colline A1 |
| **FR** | `/fr/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Pháp. **→ Gợi ý:** Bunker de commandement du groupement de points d'appui de Điện Biên Phủ |
| **JA** | `/ja/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Nhật. **→ Gợi ý:** 烈士墓地 |
| **JA** | `/ja/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Nhật. **→ Gợi ý:** A1の丘 |
| **JA** | `/ja/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Nhật. **→ Gợi ý:** ディエンビエンフー据点群司令部壕 |
| **KO** | `/ko/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 열사 묘지 |
| **KO** | `/ko/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Hàn. **→ Gợi ý:** A1 언덕 |
| **KO** | `/ko/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Hàn. **→ Gợi ý:** 디엔비엔푸 거점 집단 지휘소 벙커 |
| **ZH** | `/zh/van-hoa/dien-bien/bao-tang-chien-thang` | `block[16]` | Nghĩa trang Liệt sĩ | Nghĩa trang Liệt sĩ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Trung. **→ Gợi ý:** 烈士陵园 |
| **ZH** | `/zh/van-hoa/dien-bien/bao-tang-chien-thang` | `block[17]` | Đồi A1 | Đồi A1 | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Trung. **→ Gợi ý:** A1山 |
| **ZH** | `/zh/van-hoa/dien-bien/bao-tang-chien-thang` | `block[18]` | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ | 🔵 LOW | `untranslated` | Tên địa điểm chưa được dịch sang tiếng Trung. **→ Gợi ý:** 奠边府集群据点指挥所地堡 |
