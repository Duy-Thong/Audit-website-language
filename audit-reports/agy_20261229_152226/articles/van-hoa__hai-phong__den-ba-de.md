# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/den-ba-de`

- **Route:** `/van-hoa/hai-phong/den-ba-de`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/den-ba-de
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__den-ba-de.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-ba-de | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/den-ba-de | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-ba-de | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/den-ba-de | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/den-ba-de | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[11]` | Trước sân là hình ảnh con thuyền chở tượng Bồ Tát | Vor dem Hof steht das Bild eines Bootes, das eine Buddha-Statue trägt | `mistranslation` | Dịch sai "tượng Bồ Tát" thành "Buddha-Statue" (tượng Phật). **→ Gợi ý:** eine Bodhisattva-Statue trägt |
| `fr` | 🟠 HIGH | `blocks[11]` | Trước sân là hình ảnh con thuyền chở tượng Bồ Tát | Devant la cour se trouve l'image d'un bateau transportant une statue de Bouddha | `mistranslation` | Dịch sai "tượng Bồ Tát" thành "statue de Bouddha" (tượng Phật). **→ Gợi ý:** une statue de Bodhisattva |
| `de` | 🟡 MEDIUM | `blocks[7]` | Hàng Tổng biết chuyện và bắt gia đình nộp phạt. | erfuhr der Hàng Tổng davon und zwang ihre Familie, eine Strafe zu zahlen. | `untranslated_term` | Để sót danh từ chung tiếng Việt "Hàng Tổng" không dịch nghĩa. **→ Gợi ý:** erfuhren die Dorfältesten davon |
| `fr` | 🟡 MEDIUM | `blocks[7]` | Hàng Tổng biết chuyện và bắt gia đình nộp phạt. | le Hàng Tổng apprit l'affaire et obligea sa famille à payer une amende. | `untranslated_term` | Để sót danh từ chung tiếng Việt "Hàng Tổng" (chức dịch/làng tổng) không dịch nghĩa. **→ Gợi ý:** les notables du village apprirent l'affaire |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với chữ Hán (塔). **→ Gợi ý:** トゥオンロン塔 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Đồ Sơn, thành phố Hải Phòng. | 하이퐁시 도선坊에 속한 독산 기슭에 자리하고 있습니다. | `mixed_script` | Trộn chữ Hán (坊) vào giữa câu tiếng Hàn. **→ Gợi ý:** 하이퐁시 도선동에 속한 독산 기슭에 자리하고 있습니다. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long 탑 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với Hangul (탑). **→ Gợi ý:** 뚜옹롱 탑 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[18]` | Tháp Tường Long | Tường Long塔 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Tường Long) với chữ Hán (塔). **→ Gợi ý:** 祥龙塔 |
