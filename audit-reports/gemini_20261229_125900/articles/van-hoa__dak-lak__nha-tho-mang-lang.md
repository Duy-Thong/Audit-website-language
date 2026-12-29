# Báo cáo Audit Đa ngôn ngữ: Nhà thờ Mằng Lăng - Đắk Lắk | Deep Culture

- **Route gốc**: `/van-hoa/dak-lak/nha-tho-mang-lang`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dak-lak/nha-tho-mang-lang
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:11:15
- **Tổng số lỗi phát hiện**: `7`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dak-lak/nha-tho-mang-lang` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | Die Mằng Lăng-Kirche befindet sich in der Gemeinde Tuy An Đông, Provinz Đắk Lắk. | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng ở Phú Yên, không phải Đắk Lắk. **→ Gợi ý:** Die Mằng Lăng-Kirche befindet sich in der Gemeinde Tuy An Đông, Provinz Phú Yên. |
| **EN** | `/en/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | Mằng Lăng Church is located in Tuy An Đông Commune, Đắk Lắk Province. | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng thực tế ở Phú Yên, không phải Đắk Lắk. **→ Gợi ý:** Mằng Lăng Church is located in Tuy An Đông commune, Phú Yên province. |
| **ES** | `/es/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | La Iglesia de Mằng Lăng se encuentra en la comuna de Tuy An Đông, provincia de Đắk Lắk. | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng nằm ở Phú Yên, dịch sai thành Đắk Lắk. **→ Gợi ý:** La Iglesia de Mằng Lăng se encuentra en la comuna de Tuy An Đông, provincia de Phú Yên. |
| **FR** | `/fr/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | L'église de Mằng Lăng est située dans la commune de Tuy An Đông, province de Đắk Lắk. | 🟠 HIGH | `mistranslated` | Sai tỉnh, nhà thờ Mằng Lăng ở Phú Yên. **→ Gợi ý:** L'église de Mằng Lăng est située dans la commune de Tuy An Đông, province de Phú Yên. |
| **JA** | `/ja/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | マンラン教会はダクラク省トゥイアンドン社に位置しています。 | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng ở Phú Yên, dịch nhầm thành Đắk Lắk. **→ Gợi ý:** マンラン教会はフーイエン省トゥイアンドン社に位置しています。 |
| **KO** | `/ko/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | 망랑 성당은 닥락성 뚜이안동 사에 위치해 있습니다. | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng thuộc Phú Yên, dịch nhầm thành 닥락 (Đắk Lắk). **→ Gợi ý:** 망랑 성당은 푸옌성 뚜이안동 사에 위치해 있습니다. |
| **ZH** | `/zh/van-hoa/dak-lak/nha-tho-mang-lang` | `block[6]` | Nhà thờ Mằng Lăng tọa lạc tại xã Tuy An Đông, tỉnh Đắk Lắk. | 芒朗教堂位于Đắk Lắk省绥安东乡。 | 🟠 HIGH | `mistranslated` | Nhà thờ Mằng Lăng thuộc Phú Yên chứ không phải Đắk Lắk. **→ Gợi ý:** 芒朗教堂位于富安省绥安东乡。 |
