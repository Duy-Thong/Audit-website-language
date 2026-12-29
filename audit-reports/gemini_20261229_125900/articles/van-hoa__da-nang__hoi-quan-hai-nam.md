# Báo cáo Audit Đa ngôn ngữ: Hội quán Hải Nam - Đà Nẵng | Deep Culture

- **Route gốc**: `/van-hoa/da-nang/hoi-quan-hai-nam`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/hoi-quan-hai-nam
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:08:57
- **Tổng số lỗi phát hiện**: `9`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 2 | 0 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 2 | 0 | 0 | **2** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/van-hoa/da-nang/hoi-quan-hai-nam` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | am 10 Trần Phú, Hoi An | 🟠 HIGH | `mistranslated` | Falscher Standort, das Gebäude befindet sich in Da Nang und nicht in Hoi An. **→ Gợi ý:** am 10 Trần Phú, Da Nang |
| **EN** | `/en/van-hoa/da-nang/hoi-quan-hai-nam` | `block[6]` | tọa lạc tại số 10 đường Trần Phú, phường Hội An, thành phố Đà Nẵng | currently located at 10 Tran Phu Street, Hoi An Ward, Da Nang City | 🟠 HIGH | `mistranslated` | Phường Hội An được đặt tại Đà Nẵng trong ngữ cảnh này, dịch thành Hoi An Ward là sai địa danh hành chính. **→ Gợi ý:** currently located at 10 Tran Phu Street, Hoi An Ward, Da Nang City |
| **EN** | `/en/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | located at 10 Tran Phu, Hoi An | 🟠 HIGH | `mistranslated` | Hội quán Hải Nam nằm ở Đà Nẵng nhưng bản dịch nhầm thành Hội An. **→ Gợi ý:** located at 10 Tran Phu, Da Nang |
| **ES** | `/es/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | situado en el número 10 de Trần Phú, Hội An | 🟠 HIGH | `mistranslated` | Ubicación incorrecta, el sitio está en Da Nang y no en Hoi An. **→ Gợi ý:** situado en el número 10 de Trần Phú, Da Nang |
| **FR** | `/fr/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | situé au 10 Trần Phú, Hội An | 🟠 HIGH | `mistranslated` | Erreur de localisation, l'édifice est à Da Nang et non à Hoi An. **→ Gợi ý:** situé au 10 Trần Phú, Da Nang |
| **JA** | `/ja/van-hoa/da-nang/hoi-quan-hai-nam` | `block[6]` | phường Hội An, thành phố Đà Nẵng | ホイアン街区チャンフー通り10番地 | 🟠 HIGH | `mistranslated` | Nhầm lẫn địa danh phường Hội An thành khu vực thuộc Hội An. **→ Gợi ý:** ダナン市ホイアン街区チャンフー通り10番地 |
| **JA** | `/ja/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | ホイアンのチャンフー通り10番地に位置する | 🟠 HIGH | `mistranslated` | Hội quán nằm ở Đà Nẵng nhưng bản dịch ghi nhầm là ở Hội An. **→ Gợi ý:** ダナンのチャンフー通り10番地に位置する |
| **KO** | `/ko/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | 호이안 쩐푸 거리 10번지에 위치한 | 🟠 HIGH | `mistranslated` | Sai địa danh, hội quán ở Đà Nẵng chứ không phải Hội An. **→ Gợi ý:** 다낭 쩐푸 거리 10번지에 위치한 |
| **ZH** | `/zh/van-hoa/da-nang/hoi-quan-hai-nam` | `description` | tọa lạc tại số 10 Trần Phú, Hội An | 位于会安陈富街10号 | 🟠 HIGH | `mistranslated` | 地名错误，会馆位于岘港而不是会安。 **→ Gợi ý:** 位于岘港陈富街10号 |
