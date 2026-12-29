# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam`

- **Route:** `/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__mieu-ba-chua-xu-nui-sam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | die Anrufung der Geister, die Rituale Túc yết – Xây chầu, die Hauptzeremonie und die Rückführung der Geister | `cultural_term_error` | Dịch nhầm 'Thỉnh sắc / Hồi sắc' thành gọi/đưa hồn ma. **→ Gợi ý:** die Einholung des kaiserlichen Dekrets (Thỉnh sắc) ... Rückführung des Dekrets (Hồi sắc) |
| `en` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | the Invocation of the Spirit Tablet, the Túc yết – Xây chầu ceremonies | `cultural_term_error` | 'Thỉnh sắc' là lễ rước sắc phong của vua, dịch thành 'Invocation of the Spirit Tablet' là sai. **→ Gợi ý:** the Procession of the Royal Decree (Thỉnh sắc) |
| `fr` | 🟠 HIGH | `blocks[10]` | lễ Thỉnh sắc, lễ Túc yết – Xây chầu, lễ Chánh tế và lễ Hồi sắc | l'invocation des esprits, les rites de Túc yết – Xây chầu, la grande cérémonie et le retour des esprits | `cultural_term_error` | Dịch nhầm 'Thỉnh sắc / Hồi sắc' thành triệu hồi/đưa linh hồn. **→ Gợi ý:** la procession du décret royal (Thỉnh sắc) ... le retour du décret royal (Hồi sắc) |
| `ko` | 🟠 HIGH | `title` | Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture | 사미산 바쭈아쓰 사당 - 안장 \| Deep Culture | `mistranslated` | Phiên âm sai tên Núi Sam thành '사미산' xuyên suốt bài viết. **→ Gợi ý:** 삼산 바쭈아쓰 사당 - 안장 \| Deep Culture |
