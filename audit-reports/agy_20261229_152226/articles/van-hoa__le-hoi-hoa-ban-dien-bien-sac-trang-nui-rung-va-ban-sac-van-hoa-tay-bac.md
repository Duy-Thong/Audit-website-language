# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac`

- **Route:** `/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[16]` | những trò chơi, hoạt động thể thao dân gian như ném còn, kéo co, đẩy gậy | des jeux et des activités sportives folkloriques tels que le ném còn, le tir à la corde, le poussin-poussant | `mistranslation` | Dịch sai nghĩa hoàn toàn: môn thể thao dân tộc 'đẩy gậy' bị dịch thành 'le poussin-poussant' ('poussin' là gà con). | des jeux et des activités sportives folkloriques tels que le ném còn, le tir à la corde, le poussé de bâton |
| `ko` | 🟠 HIGH | `blocks[9]` | hoa ban gắn với câu chuyện tình yêu giữa nàng Ban và chàng Khum. | 민간 설화에 따르면 반꽃은 반 낭과 쿰 낭의 사랑 이야기와 연결된다. | `mistranslation` | Dịch sai giới tính nhân vật: 'chàng Khum' (chàng trai) bị dịch thành '쿰 낭' (낭/娘 là cô gái). | 민간 설화에 따르면 반꽃은 반 낭자와 쿰 도령의 사랑 이야기와 연결된다. |
| `de` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `de` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `en` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `en` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `es` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `es` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `fr` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `fr` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `ja` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `ja` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `ko` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `ko` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
| `zh` | 🟡 MEDIUM | `blocks` | 22 items | 23 items: blocks[2] sót tiêu đề VI, blocks[4] thêm tiêu đề dịch | `array_mismatch` | blocks[2] giữ nguyên tiêu đề tiếng Việt và blocks[4] chèn thêm tiêu đề dịch, làm lệch số phần tử (23 vs 22). | Dịch blocks[2] và xóa blocks[4] bị lặp. |
| `zh` | 🟡 MEDIUM | `headings` | 4 items (headings[0] là tiêu đề bài) | 5 items: headings[0] sót tiêu đề VI, headings[1] lặp tiêu đề dịch | `array_mismatch` | Sót tiêu đề tiếng Việt chưa dịch ở headings[0] và thêm tiêu đề đã dịch ở headings[1], làm lệch số phần tử (5 vs 4). | Xóa headings[0] tiếng Việt, giữ lại tiêu đề đã dịch. |
