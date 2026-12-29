# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet`

- **Route:** `/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: Von den Flüssen – Wo die Gemeinschaft der Vietnamesen entstand | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: From the rivers – Where the Vietnamese community took shape | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: De los ríos – Donde se formó la comunidad vietnamita | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: Des fleuves – Là où se forme la communauté vietnamienne | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: 川から――ベトナム人の共同体が形成された場所 | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: 강에서부터 – 베트남인의 공동체가 형성된 곳 | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks[43]` | Cơm tấm, hủ tiếu, bánh xèo hay canh chua là những món ăn quen thuộc | 껌땀, 후띠에우, 반쎄오 또는 똥챠이는 남쪽 땅의 풍요로움을 반영하는 익숙한 음식이다. | `mistranslation_cultural_term` | Món 'canh chua' bị phiên âm sai nghiêm trọng thành '똥챠이' (gây hiểu nhầm nghĩa thô tục trong tiếng Hàn). **→ Gợi ý:** Sửa thành '까인쭈어' (hoặc '까인쭈어(신맛 수프)'). |
| `zh` | 🟠 HIGH | `blocks` | Trên dải đất hình chữ S, có những hình ảnh đã trở nên thân thuộc trong ký ức của nhiều thế hệ... | blocks[4]: 从河流开始——越南人社区形成之地 | `array_mismatch_missing_intro` | blocks có 71 phần tử so với 72 của vi do thiếu hoàn toàn đoạn mở đầu (vi.blocks[4]). **→ Gợi ý:** Dịch và chèn lại đoạn mở đầu vào blocks[4] cho khớp 72 phần tử với bản tiếng Việt. |
| `de` | 🟡 MEDIUM | `blocks[21]` | các thành viên lại quây quần trước bàn thờ, thắp nén hương tưởng nhớ ông bà, tổ tiên. | versammeln sich die Familienmitglieder vor dem Altar und entzünden eine Räucherstäbchen | `grammar_error` | Sai giống mạo từ tiếng Đức: 'Räucherstäbchen' là danh từ giống trung (das), không dùng 'eine'. **→ Gợi ý:** Sửa 'eine Räucherstäbchen' thành 'ein Räucherstäbchen' hoặc 'Räucherstäbchen'. |
| `es` | 🟡 MEDIUM | `headings[4]` | Từ tấm áo nâu đến tà áo dài – Dáng hình người Việt qua thời gian | Del hábito de color pardo al túnica larga – La figura del vietnamita a través del tiempo | `grammar_error` | Sai giống mạo từ tiếng Tây Ban Nha: 'túnica' là giống cái nên phải dùng 'a la túnica larga', không dùng 'al'. **→ Gợi ý:** Sửa 'al túnica larga' thành 'a la túnica larga' (cũng áp dụng cho blocks[26]). |
| `ko` | 🟡 MEDIUM | `blocks[53]` | Khi thời khắc giao thừa đến, các thành viên trong gia đình thường quây quần | 교체의 순간이 다가오면 가족 구성원들은 보통 둘러앉아 새해 제사를 지내고 | `mistranslation` | 'thời khắc giao thừa' bị dịch máy thành '교체의 순간' (khoảnh khắc thay thế), sai nghĩa văn hóa. **→ Gợi ý:** Sửa thành '제야의 순간' hoặc '섣달 그믐 자정이 다가오면'. |
| `zh` | 🟡 MEDIUM | `blocks[32]` | Áo dài được cải tiến qua nhiều giai đoạn... Tà áo dài xuất hiện trong trường học | Áo dài经过多个阶段在款式、剪裁和面料上的改良... Áo dài的衣摆出现在学校 | `mixed_script_untranslated` | Trộn chữ Latin có dấu 'Áo dài' vào câu tiếng Trung (trong khi tiêu đề đã dịch là '长衫'). **→ Gợi ý:** Thống nhất dùng '奥黛' hoặc '越式长衫' thay cho 'Áo dài'. |
| `de` | 🔵 LOW | `blocks[48]` | Trong nhiều gia đình người Kinh, bàn thờ tổ tiên luôn được đặt ở nơi trang trọng. | In vielen Familien der Kinh steht der Ahnentaltar stets an einem würdigen Ort. | `typo` | Lỗi chính tả tiếng Đức: 'Ahnentaltar' (thừa chữ t). **→ Gợi ý:** Sửa 'Ahnentaltar' thành 'Ahnenaltar'. |
