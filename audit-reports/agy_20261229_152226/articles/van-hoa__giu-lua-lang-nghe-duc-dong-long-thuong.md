# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong`

- **Route:** `/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__giu-lua-lang-nghe-duc-dong-long-thuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[8]` | ..."Đồng nát thì về cầu Nôm, con gái nỏ mồm thì về với cha". | ..."Scrap bronze goes back to Nom Bridge, girls with no mouth go back to their father." | `mistranslation` | Dịch sai nghĩa 'con gái nỏ mồm' (lắm lời, đanh đá) thành 'girls with no mouth' (cô gái không có miệng). **→ Gợi ý:** Sửa thành 'sharp-tongued girls' hoặc 'loud-mouthed girls'. |
| `ko` | 🟠 HIGH | `blocks[10]` | Nếu như trước đây làng chuyên đúc tượng, đỉnh và chuông lớn... | 예전에는 마을이 상과 대형 종, 북을 전문으로 주조했다면... | `mistranslation` | Dịch sai 'đỉnh' (đỉnh đồng/lư hương) thành '북' (cái trống). **→ Gợi ý:** Sửa '북' thành '향로(또는 솥, 정)'. |
| `zh` | 🟠 HIGH | `blocks[8]` | ...thu gom đồng phế liệu ở làng Nôm kề bên... | ...与邻近的农村收集废铜活动联系起来... | `wrong_place_name` | Dịch sai tên riêng 'làng Nôm' thành danh từ chung '农村' (nông thôn). **→ Gợi ý:** Sửa '农村' thành '农村（Nôm村）'. |
| `en` | 🟡 MEDIUM | `blocks` | 21 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 22 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (22 vs 21) do blocks[4] chèn thêm một bản dịch tiêu đề khác, làm lệch chỉ số các block sau. **→ Gợi ý:** Xóa blocks[4] bị lặp. |
| `en` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] Keeping the Fire of..., [1] Keeping the Fire Alive in... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1] với hai biến thể dịch khác nhau. **→ Gợi ý:** Xóa headings[1] bị lặp, chỉ giữ 1 tiêu đề bài ở headings[0]. |
| `ko` | 🟡 MEDIUM | `blocks` | 21 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 22 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (22 vs 21) do blocks[4] chèn thêm bản dịch tiêu đề lặp lại. **→ Gợi ý:** Xóa blocks[4] bị lặp và thống nhất phiên âm '롱트엉' ở blocks[2]. |
| `ko` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] 로엉트엉 동 주조..., [1] 롱트엉 동 주조... | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1], đồng thời phiên âm Lộng Thượng không nhất quán ('로엉트엉' vs '롱트엉'). **→ Gợi ý:** Xóa headings[1] bị lặp và thống nhất dùng '롱트엉'. |
| `zh` | 🟡 MEDIUM | `blocks` | 21 phần tử (blocks[2] là tiêu đề bài, blocks[4] là đoạn mở đầu) | 22 phần tử: blocks[2] và blocks[4] đều là tiêu đề bài | `array_mismatch` | Lệch số phần tử blocks (22 vs 21) do blocks[4] chèn thêm bản dịch tiêu đề lặp lại. **→ Gợi ý:** Xóa blocks[4] bị lặp. |
| `zh` | 🟡 MEDIUM | `headings` | 4 phần tử (tiêu đề bài + 3 mục H2) | 5 phần tử: [0] 守护浪上铜铸村之火, [1] 守护同铸铜村的炉火 | `array_mismatch` | Lệch số phần tử headings (5 vs 4) do lặp tiêu đề bài ở headings[1], đồng thời dịch tên làng Lộng Thượng không nhất quán (浪上, 同铸, 同上, 陇上). **→ Gợi ý:** Xóa headings[1] bị lặp và thống nhất một tên gọi cho Lộng Thượng (như 陇上 hoặc 弄上). |
