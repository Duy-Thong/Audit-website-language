# Báo cáo Audit Đa ngôn ngữ: Tây An Cổ Tự - An Giang | Deep Culture

- **Route gốc**: `/van-hoa/an-giang/tay-an-co-tu`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tay-an-co-tu
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 07:42:03
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/an-giang/tay-an-co-tu` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/an-giang/tay-an-co-tu` | 🔵 LOW | 0 | 0 | 0 | 2 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa/an-giang/tay-an-co-tu` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa/an-giang/tay-an-co-tu` | 🟠 HIGH | 0 | 1 | 1 | 1 | **3** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **ES** | `/es/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | hậu tổ | patio trasero | 🟠 HIGH | `mistranslated` | 'Hậu tổ' là nhà thờ tổ, không phải 'patio trasero' (sân sau). **→ Gợi ý:** la casa de los ancestros |
| **DE** | `/de/van-hoa/an-giang/tay-an-co-tu` | `block[11]` | nhà khói | Rauchhaus | 🟡 MEDIUM | `unnatural_phrasing` | 'Rauchhaus' là dịch sát nghĩa đen nhưng không phản ánh đúng công năng là nhà bếp trong chùa. **→ Gợi ý:** die Küche |
| **ES** | `/es/van-hoa/an-giang/tay-an-co-tu` | `block[11]` | nhà khói | casa de humo | 🟡 MEDIUM | `unnatural_phrasing` | 'Casa de humo' không phải là thuật ngữ chỉ nhà bếp trong chùa. **→ Gợi ý:** la cocina |
| **DE** | `/de/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | Tây lang | Tây-lang-Gebäude | 🔵 LOW | `untranslated` | Thuật ngữ 'Tây lang' (hành lang phía Tây) nên được dịch thay vì giữ nguyên. **→ Gợi ý:** den Westflügel |
| **ES** | `/es/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | Tây lang | ala oeste | 🔵 LOW | `untranslated` | Dịch đúng nghĩa nhưng cần nhất quán với thuật ngữ kiến trúc chùa. **→ Gợi ý:** el ala oeste (Tây lang) |
| **FR** | `/fr/van-hoa/an-giang/tay-an-co-tu` | `block[11]` | nhà khói | nhà khói | 🔵 LOW | `untranslated` | Thuật ngữ 'nhà khói' (nhà bếp/nhà nấu ăn) chưa được dịch sang tiếng Pháp. **→ Gợi ý:** la cuisine |
| **FR** | `/fr/van-hoa/an-giang/tay-an-co-tu` | `block[8]` | Hòa thượng Hoàng Ân sửa sang khu hậu tổ và chánh điện | le vénérable Hoàng Ân fit rénover la zone du hậu tổ et le chánh điện | 🔵 LOW | `untranslated` | Các thuật ngữ Phật giáo 'hậu tổ' và 'chánh điện' nên được dịch thay vì giữ nguyên tiếng Việt. **→ Gợi ý:** le vénérable Hoàng Ân fit rénover la zone des ancêtres et le sanctuaire principal |
