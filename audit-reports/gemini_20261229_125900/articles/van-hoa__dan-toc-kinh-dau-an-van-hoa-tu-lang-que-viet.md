# Báo cáo Audit Đa ngôn ngữ: Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Toàn quốc | Deep Culture

- **Route gốc**: `/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet`
- **URL Tiếng Việt**: https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 06:12:00
- **Tổng số lỗi phát hiện**: `6`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route cụ thể | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🔴 CRITICAL | 1 | 0 | 0 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟠 HIGH | 0 | 3 | 0 | 0 | **3** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **DE** (German (Deutsch)) | `/de/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ES** (Spanish (Español)) | `/es/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | 🟡 MEDIUM | 0 | 0 | 1 | 1 | **2** |

## 2. Bảng chi tiết lỗi dịch cần sửa

| Ngôn ngữ | Route cụ thể | Vị trí | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `description` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ: dòng sông uốn quanh cánh đồng, lũy tre đầu làng, mái đình cổ... | From the rivers – Where the Vietnamese community took shape From very early on, ancient Vietnamese inhabitants lived in the Northern and North Central... | 🔴 CRITICAL | `mistranslated` | Bản dịch tiếng Anh của phần description bị nhầm lẫn nội dung với phần block số 6, không dịch đúng bản gốc mô tả Việt Nam hình chữ S. **→ Gợi ý:** On the S-shaped strip of land, there are images that have become familiar in the memory of many generations: rivers winding around fields, bamboo hedges at the village entrance, ancient communal roof… |
| **KO** | `/ko/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `block[31]` | áo tứ thân | 사탕옷 | 🟠 HIGH | `mistranslated` | Áo tứ thân bị dịch sai thành 사탕옷 (áo kẹo/áo đường), cần giữ nguyên hoặc chuyển tự thành 아오뜨선. **→ Gợi ý:** 아오 뜨선 |
| **KO** | `/ko/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `block[32]` | áo ngũ thân | 오탕옷 | 🟠 HIGH | `mistranslated` | Áo ngũ thân bị dịch sai thành 오탕옷, cần giữ nguyên hoặc chuyển tự thành 아오 응우선. **→ Gợi ý:** 아오 응우선 |
| **KO** | `/ko/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `block[45]` | canh chua | 똥챠이는 | 🟠 HIGH | `mistranslated` | Canh chua bị dịch sai hoàn toàn thành 똥챠이. **→ Gợi ý:** 까인쭈아 |
| **ES** | `/es/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `block[27]` | Từ tấm áo nâu đến tà áo dài | Del hábito de color pardo al túnica larga | 🟡 MEDIUM | `unnatural_phrasing` | Sai giống ngữ法 (túnica là danh từ giống cái nên phải là la túnica larga). **→ Gợi ý:** Del hábito de color pardo a la túnica larga |
| **ES** | `/es/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet` | `title` | Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Toàn quốc \| Deep Culture | Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Todo el pais \| Deep Culture | 🔵 LOW | `unnatural_phrasing` | Thiếu dấu phát âm tiếng Tây Ban Nha ở từ país. **→ Gợi ý:** Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Todo el país \| Deep Culture |
