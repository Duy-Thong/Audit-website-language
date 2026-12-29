# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac`

- **Route:** `/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Đức và xóa phần tử lặp ở headings[1], blocks[4] |
| `en` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Anh và xóa phần tử lặp ở headings[1], blocks[4] |
| `es` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Tây Ban Nha và xóa phần tử lặp ở headings[1], blocks[4] |
| `fr` | 🟠 HIGH | `blocks[19]` | hỗn hợp riềng và thính gạo | un mélange de riz gluant et de galanga | `mistranslation` | 'thính gạo' (bột gạo rang) bị dịch sai thành 'riz gluant' (gạo nếp). | un mélange de galanga et de poudre de riz grillé |
| `fr` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Pháp và xóa phần tử lặp ở headings[1], blocks[4] |
| `ja` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Nhật và xóa phần tử lặp ở headings[1], blocks[4] |
| `ko` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Hàn và xóa phần tử lặp ở headings[1], blocks[4] |
| `zh` | 🟠 HIGH | `blocks[19]` | hỗn hợp riềng và thính gạo | 山柰和米糠的混合物 | `mistranslation` | 'thính gạo' (gạo rang giã nhỏ) bị dịch sai thành '米糠' (cám gạo). | 良姜和炒米粉的混合物 |
| `zh` | 🟠 HIGH | `title, h1, headings[0..1], blocks[2..4]` | Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc | headings len 5 vs 4; blocks len 32 vs 31 (untranslated h1 + duplicate translated title) | `array_mismatch_untranslated` | title, h1, headings[0], blocks[2] giữ nguyên tiếng Việt chưa dịch, đồng thời chèn thêm bản dịch ở headings[1] và blocks[4] gây lệch mảng. | Dịch title, h1, headings[0], blocks[2] sang tiếng Trung và xóa phần tử lặp ở headings[1], blocks[4] |
| `de` | 🟡 MEDIUM | `blocks[19]` | hỗn hợp riềng và thính gạo | eine Mischung aus Ingwer und geröstetem Reismehl | `mistranslation` | 'riềng' (riềng/Galgant) bị dịch thành 'Ingwer' (gừng). | eine Mischung aus Galgant und geröstetem Reismehl |
| `es` | 🟡 MEDIUM | `blocks[19]` | hỗn hợp riềng và thính gạo | una mezcla de riềng y thính de arroz | `untranslated_term` | Để nguyên từ 'riềng' và 'thính' tiếng Việt giữa câu tiếng Tây Ban Nha. | una mezcla de galanga y harina de arroz tostado |
| `ja` | 🟡 MEDIUM | `blocks[19]` | hỗn hợp riềng và thính gạo | リョウと米粉の混合物 | `mistranslation` | 'riềng' phiên âm thành 'リョウ' khó hiểu, và 'thính gạo' (gạo rang xay) dịch thành '米粉' (bột gạo sống). | ガランガル（ナンキョウ）と煎り米粉の混合物 |
| `ko` | 🟡 MEDIUM | `description, blocks[6], blocks[8], blocks[10], blocks[12]` | Sơn La | Sơn La의 타이족 | `mixed_script` | Để nguyên chữ Latin có dấu 'Sơn La' giữa câu tiếng Hàn (đoạn sau lại dùng '산라'). | 선라(Sơn La) |
| `zh` | 🟡 MEDIUM | `description, blocks[6..12], blocks[23..29]` | Sơn La / mắc khén / hạt dổi / chẳm chéo | Sơn La泰族 / mắc khén和hạt dổi / 蘸着chẳm chéo | `mixed_script` | Trộn nhiều từ tiếng Việt có dấu ('Sơn La', 'mắc khén', 'hạt dổi', 'chẳm chéo') trực tiếp vào câu tiếng Trung. | 山罗 / 野花椒（mắc khén） / 草果（hạt dổi） / 傣族蘸水（chẳm chéo） |
| `ko` | 🔵 LOW | `blocks[21]` | Khi cá chuyển sang màu vàng | 생선가 누런빛으로 변하고 | `grammar_error` | Lỗi tiểu từ tiếng Hàn: '생선' có phụ âm cuối nên phải dùng '생선이', không dùng '생선가'. | 생선이 누런빛으로 변하고 |
