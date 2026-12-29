# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap`

- **Route:** `/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🔵 LOW | 2 | 0 | 0 | 2 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[12]` | nghi thức trình chúc văn tôn vinh công đức tiên đế | the ritual of presenting the congratulatory text honoring the merits of the late emperor | `mistranslation` | Dịch sai thuật ngữ văn hóa: 'chúc văn' (bài văn tế/khấn) bị dịch thành 'congratulatory text' (văn chúc mừng). | the ritual of presenting the ceremonial eulogy (chúc văn) honoring the merits of the late emperor |
| `en` | 🟡 MEDIUM | `blocks[15]` | diễn tấu cồng chiêng, chơi bài điếm của đồng bào Mường | gong performances, and bai diem singing of the Muong people | `mistranslation` | Dịch sai nghĩa: 'chơi bài điếm' là trò chơi dân gian đánh bài của người Mường, không phải hát ('singing'). | gong performances, and bai diem card game of the Muong people |
| `zh` | 🔵 LOW | `blocks` | 22 items (lặp tiêu đề ở blocks[2] và blocks[4]) | 21 items (bỏ dòng tiêu đề lặp ở blocks[4]) | `array_mismatch` | Bản tiếng Trung bỏ dòng tiêu đề lặp tương ứng blocks[4] của bản tiếng Việt, làm lệch số phần tử (21 vs 22). | Đồng bộ cấu trúc blocks giữa vi và zh nếu cần. |
| `zh` | 🔵 LOW | `headings` | 5 items (lặp tiêu đề ở headings[0] và headings[1]) | 4 items (chỉ giữ 1 tiêu đề ở headings[0], bỏ dòng tiêu đề lặp) | `array_mismatch` | Bản tiếng Việt lặp 2 dòng tiêu đề ở headings[0] và headings[1]; bản tiếng Trung gộp còn 1 dòng nên lệch số phần tử (4 vs 5). | Đồng bộ cấu trúc headings giữa vi và zh nếu cần. |
