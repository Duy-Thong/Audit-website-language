# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/tran-dia-phao-105mm`

- **Route:** `/van-hoa/dien-bien/tran-dia-phao-105mm`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/tran-dia-phao-105mm
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__tran-dia-phao-105mm.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tran-dia-phao-105mm | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 4 | 1 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/tran-dia-phao-105mm | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tran-dia-phao-105mm | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/tran-dia-phao-105mm | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/tran-dia-phao-105mm | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7]` | Đại đội 806, Tiểu đoàn 954, Trung đoàn 45, Đại đoàn 351 | 第351大団第45連隊第954大隊第806大隊 | `wrong_terminology` | Dịch sai cấp đơn vị quân đội 'Đại đội' (806, 805) thành '大隊' (tiểu đoàn), trùng với cấp 'Tiểu đoàn 954' (第954大隊). **→ Gợi ý:** 第351大団第45連隊第954大隊第806中隊 (và 第805中隊 ở headings/blocks[9]) |
| `ko` | 🟠 HIGH | `blocks[7]` | Đại đội 806, Tiểu đoàn 954, Trung đoàn 45, Đại đoàn 351 | 806대대, 954연대, 45연대, 351대단의 | `wrong_terminology` | Dịch sai cấp đơn vị quân đội: 'Đại đội 806' thành '806대대' (tiểu đoàn) và 'Tiểu đoàn 954' thành '954연대' (trung đoàn). Tương tự với 805대대. **→ Gợi ý:** 351대단 45연대 954대대 806중대의 (và 805중대) |
| `zh` | 🟠 HIGH | `headings[2]` | Đại đội 806 và những loạt đạn đầu tiên vào Him Lam | 105毫米炮阵地与越南人民军在奠边府战场上的特别战功 - 在奠边府战场国家特别遗迹中... - 806连与射向欣蓝的第一批炮弹 | `array_mismatch` | Lệch mảng headings (13 vs 14) và blocks (20 vs 21): gộp cả tiêu đề blocks[4], đoạn văn blocks[5] và headings[2] thành một chuỗi dài duy nhất. **→ Gợi ý:** Tách riêng headings[2] ('806连与射向欣蓝的第一批炮弹'), blocks[4] và blocks[5] khớp với bản tiếng Việt. |
| `en` | 🟡 MEDIUM | `headings` | headings có 14 phần tử (không gồm câu mở đầu blocks[4]) | headings có 15 phần tử, thừa headings[2]: 105 mm Artillery Positions and the Special Feats... | `array_mismatch` | Lệch số phần tử mảng headings (15 vs 14) do tiêu đề đoạn mở đầu ở blocks[4] bị đưa thêm vào headings[2]. **→ Gợi ý:** Xóa phần tử thừa ở headings[2] để khớp cấu trúc 14 headings của bản tiếng Việt. |
| `fr` | 🟡 MEDIUM | `headings[10]` | Tượng đài Kéo Pháo | Monument du Traction de Canon | `grammar` | Sai giống ngữ pháp tiếng Pháp: 'traction' là danh từ giống cái (la traction) nên không thể dùng mạo từ giống đực 'du'. **→ Gợi ý:** Monument de la Traction de Canon |
| `ja` | 🟡 MEDIUM | `headings` | headings có 14 phần tử (không gồm câu mở đầu blocks[4]) | headings có 15 phần tử, thừa headings[2]: 105mm砲陣地とディエンビエンフー戦場における... | `array_mismatch` | Lệch số phần tử mảng headings (15 vs 14) do tiêu đề đoạn mở đầu ở blocks[4] bị đưa thêm vào headings[2]. **→ Gợi ý:** Xóa phần tử thừa ở headings[2] để khớp cấu trúc 14 headings của bản tiếng Việt. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | trong đó có sân bay Mường Thanh... gồm 9 hầm pháo | 중요한 목표물, including 므엉타인 비행장... 9개의 포 bunker와 | `untranslated_word` | Sót từ tiếng Anh 'including' và 'bunker' chưa dịch giữa câu tiếng Hàn. **→ Gợi ý:** Dùng '포함한' thay cho 'including' và '포 진지/포 엄폐호' thay cho 'bunker'. |
| `ko` | 🟡 MEDIUM | `headings` | headings có 14 phần tử (không gồm câu mở đầu blocks[4]) | headings có 15 phần tử, thừa headings[2]: 105mm 포병 진지와 디엔비엔푸 전장에서의... | `array_mismatch` | Lệch số phần tử mảng headings (15 vs 14) do tiêu đề đoạn mở đầu ở blocks[4] bị đưa thêm vào headings[2]. **→ Gợi ý:** Xóa phần tử thừa ở headings[2] để khớp cấu trúc 14 headings của bản tiếng Việt. |
| `ko` | 🔵 LOW | `blocks[5]` | nay thuộc phường Điện Biên Phủ | 현재는 디엔비엔푸엔 방에 속하며 | `typo` | Lỗi chính tả tên địa danh '디엔비엔푸엔' (thừa âm '엔' ở cuối). **→ Gợi ý:** 현재는 디엔비엔푸 방에 속하며 |
