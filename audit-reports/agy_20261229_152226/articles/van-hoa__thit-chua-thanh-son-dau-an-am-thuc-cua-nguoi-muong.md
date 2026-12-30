# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong`

- **Route:** `/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🔵 LOW | 2 | 0 | 0 | 2 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | 🔵 LOW | 2 | 0 | 0 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[22], blocks[23]` | lá đinh lăng | Indian pennywort leaves | `cultural_term_mistranslation` | 'Indian pennywort' là rau má (Centella asiatica), không phải lá đinh lăng (Polyscias fruticosa). | Sửa thành 'Ming aralia leaves' hoặc 'dinh lang leaves (Polyscias fruticosa)'. |
| `ja` | 🟠 HIGH | `blocks[22], blocks[23]` | lá đinh lăng | ゴボウの葉 | `cultural_term_mistranslation` | 'ゴボウの葉' là lá ngưu bàng (burdock), dịch sai hoàn toàn 'lá đinh lăng'. | Sửa thành 'タイワンモミジの葉' hoặc 'ディンランの葉'. |
| `ko` | 🟠 HIGH | `headings[4], blocks[23..32]` | Thịt chua Thanh Sơn / thính | 짜우 티트 타인선 / 짜우 티트 / 볶은 쌀가루 | `mistranslation_inconsistency` | Nửa đầu bài dịch 'thịt chua' là '티추아', 'thính' là '싱'; nửa sau tự ý đổi thành '짜우 티트' (sai tên món) và '볶은 쌀가루'. | Thống nhất dùng '티추아' và '싱' xuyên suốt toàn bài. |
| `de` | 🟡 MEDIUM | `blocks[10]` | thính ngô tự giã | selbst gestampftem Mais-Reismehl | `mistranslation` | 'thính ngô' là bột ngô rang, dịch thành 'Mais-Reismehl' (bột gạo-ngô) bị sai thành phần gạo. | Sửa thành 'selbst gestampftem geröstetem Maismehl'. |
| `de` | 🟡 MEDIUM | `blocks[7], blocks[13]` | Thịt lợn chua Thanh Sơn / “Lạ lùng rêu đá, đậm đà thịt chua” | Thịt lợn chua Thanh Sơn / „Lạ lùng rêu đá, đậm đà thịt chua“ | `untranslated_text` | Chú thích ảnh blocks[7] hoàn toàn chưa dịch; câu tục ngữ ở blocks[13] không có bản dịch tiếng Đức kèm theo. | Dịch chú thích ảnh sang tiếng Đức và bổ sung nghĩa tiếng Đức cho câu nói dân gian. |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[26..32]` | thịt chua Thanh Sơn / người Mường | Thanh Sơn酸肉 / Mường族人 | `mixed_script_inconsistency` | Nửa đầu bài dịch là '青山酸肉' và '芒族' nhưng từ phần cuối lại để nguyên chữ Latin có dấu 'Thanh Sơn酸肉', 'Mường族人'. | Thống nhất dùng '青山酸肉' và '芒族' xuyên suốt bài. |
| `de` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `en` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt ở headings[0]/blocks[2] và thêm bản dịch ở headings[1]/blocks[4], gây lệch độ dài mảng. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `es` | 🔵 LOW | `blocks[23], blocks[24], blocks[30], blocks[32]` | lá đinh lăng / thính | hojas de đinh lăng / proporción de thính | `untranslated_term` | Sót từ tiếng Việt có dấu ('đinh lăng', 'thính') giữa câu tiếng Tây Ban Nha. | Dùng 'harina tostada' cho 'thính' và chú thích cho 'đinh lăng'. |
| `es` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `fr` | 🔵 LOW | `blocks[10], blocks[15..32], blocks[23..24]` | thính / lá đinh lăng | du thính de maïs / feuilles de đinh lăng | `untranslated_term` | Để nguyên từ tiếng Việt có dấu ('thính', 'đinh lăng') giữa câu tiếng Pháp mà không giải thích. | Dùng 'poudre de riz/maïs grillé' và 'feuilles de Polyscias fruticosa (đinh lăng)'. |
| `fr` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `ja` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `ko` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
| `zh` | 🔵 LOW | `headings, blocks` | Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường | (headings 5 vs 4; blocks 33 vs 32: lặp tiêu đề tiếng Việt và bản dịch ở headings[0..1], blocks[2,4]) | `array_length_mismatch` | Giữ tiêu đề gốc tiếng Việt và thêm bản dịch làm lệch số phần tử so với bản gốc. | Đồng bộ cấu trúc mảng với bản tiếng Việt. |
