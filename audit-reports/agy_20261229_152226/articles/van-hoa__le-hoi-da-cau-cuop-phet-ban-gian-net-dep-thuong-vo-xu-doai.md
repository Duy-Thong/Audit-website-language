# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai`

- **Route:** `/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `description` | Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài | The Đả cầu (shuttlecock kicking) and cướp phết (seizing the wooden ball) festival of Bàn Giản | `mistranslation` | Dịch sai thuật ngữ văn hóa: 'Đả cầu' (đánh quả cầu gỗ bằng mồng phết) bị nhầm thành 'đá cầu' (shuttlecock kicking). | The Đả cầu (wooden ball-hitting) and cướp phết (seizing the wooden ball) festival of Bàn Giản |
| `zh` | 🟠 HIGH | `blocks[13]` | dệt nên bức tranh hội xuân mùng 7 tháng Giêng trọn vẹn sắc màu. | 织就了正月十七春日庙会色彩斑斓的完整画卷。 | `date_number_error` | Dịch sai ngày lễ hội: 'mùng 7 tháng Giêng' bị dịch thành '正月十七' (ngày 17 tháng Giêng). | 织就了正月初七春日庙会色彩斑斓的完整画卷。 |
| `zh` | 🟠 HIGH | `blocks[5]` | Diễn ra vào ngày mùng 7 tháng Giêng âm lịch tại thôn Đông Lai, xã Liên Hòa, tỉnh Phú Thọ | 于农历正月十七在富寿省莲和乡东来村（原永福省立石县Bàn Giản乡辖地）举行 | `date_number_error` | Dịch sai ngày lễ hội: 'mùng 7 tháng Giêng' (初七) bị dịch thành '正月十七' (ngày 17 tháng Giêng) ở description, blocks[5] và blocks[13]. | 于农历正月初七在富寿省莲和乡东来村（原永福省立石县Bàn Giản乡辖地）举行 |
| `en` | 🟡 MEDIUM | `blocks` | 19 items | 20 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (20 vs 19). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `en` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `ja` | 🟡 MEDIUM | `blocks` | 19 items | 20 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (20 vs 19). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `ja` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `ko` | 🟡 MEDIUM | `blocks` | 19 items | 20 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (20 vs 19). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | nét đẹp thượng võ đặc sắc của miền quê Bàn Giản xưa | 이 축제는 옛 Bàn Giản 마을 특유의 뛰어난 무예 정신의 아름다움을 그대로 간직했을 뿐만 아니라 | `untranslated_fragment` | Sót tên địa danh Latin tiếng Việt 'Bàn Giản' giữa câu tiếng Hàn, không nhất quán với '반지안' ở các đoạn trước. | 이 축제는 옛 반지안 마을 특유의 뛰어난 무예 정신의 아름다움을 그대로 간직했을 뿐만 아니라 |
| `ko` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `zh` | 🟡 MEDIUM | `blocks` | 19 items | 20 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (20 vs 19). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `zh` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `ja` | 🔵 LOW | `blocks[11]` | dâng gà thờ, bánh giầy, hương hoa, rượu và trầu cau lên bàn thờ. | 各村の代表が鶏の供物、餅、香花、酒、槟榔を恭敬に祭壇に捧げます。 | `mixed_characters` | Dùng chữ Hán giản thể '槟' (Trung Quốc) thay vì chữ Kanji Nhật chuẩn '檳' (檳榔 hoặc ビンロウ). | 各村の代表が鶏の供物、餅、香花、酒、檳榔を恭敬に祭壇に捧げます。 |
