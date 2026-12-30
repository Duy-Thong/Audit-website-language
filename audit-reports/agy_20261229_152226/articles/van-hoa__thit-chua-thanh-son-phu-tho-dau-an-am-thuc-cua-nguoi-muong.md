# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong`

- **Route:** `/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 3 | 1 | 0 | 2 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[20]` | Ngô hoặc gạo được rang vàng, sau đó nghiền thành thính | Glutinous or regular rice is roasted until golden, then ground into thính | `mistranslation` | Dịch sai 'Ngô' (bắp/ngô) thành 'Glutinous' (gạo nếp). | Sửa thành 'Corn or rice is roasted until golden...'. |
| `ja` | 🟠 HIGH | `blocks[20]` | Ngô hoặc gạo được rang vàng, sau đó nghiền thành thính | 米または米飯を炒めて黄色くし、その後粉砕してトゥイン（炒り米粉）を作る。 | `mistranslation` | Dịch sai hoàn toàn 'Ngô hoặc gạo' (ngô hoặc gạo) thành '米または米飯' (gạo hoặc cơm). | Sửa thành 'トウモロコシまたは米を黄金色に炒り...'. |
| `ko` | 🟠 HIGH | `blocks[20]` | Ngô hoặc gạo được rang vàng | 응오(Ngô) 또는 쌀을 노릇하게 볶은 뒤 | `untranslated_term` | Không dịch từ 'Ngô' (ngô/bắp) mà phiên âm thành '응오(Ngô)', gây khó hiểu cho người đọc Hàn Quốc. | Sửa '응오(Ngô)' thành '옥수수'. |
| `zh` | 🟠 HIGH | `blocks[20]` | Ngô hoặc gạo được rang vàng | 将稻米或糯米炒至金黄 | `mistranslation` | Dịch sai 'Ngô hoặc gạo' (ngô hoặc gạo) thành '稻米或糯米' (gạo tẻ hoặc gạo nếp). | Sửa thành '将玉米或大米炒至金黄'. |
| `ja` | 🟡 MEDIUM | `blocks[23], blocks[24]` | lá đinh lăng | ゴジュケイの葉 | `cultural_term_mistranslation` | Dịch 'lá đinh lăng' thành 'ゴジュケイの葉' (không đúng loài cây đinh lăng). | Sửa thành 'タイワンモミジの葉' hoặc 'ディンランの葉'. |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[23..32]` | thịt chua | 넴 찌어(Thịt chua) | `mistranslation_inconsistency` | Nửa đầu bài dùng '찟쭈아', nửa sau lại đổi thành '넴 찌어(Thịt chua)' dễ gây nhầm với nem chua. | Thống nhất dùng '티추아(Thịt chua)' xuyên suốt toàn bài. |
| `zh` | 🟡 MEDIUM | `headings[4], blocks[26..32]` | Thanh Sơn Phú Thọ / người Mường | Thanh Sơn Phú Thọ酸肉 / Mường族 | `mixed_script_inconsistency` | Nửa đầu dịch là '富寿省青山' và '芒族', nửa sau trộn chữ Latin có dấu 'Thanh Sơn Phú Thọ酸肉', 'Mường族'. | Thống nhất dùng '富寿青山酸肉' và '芒族'. |
| `en` | 🔵 LOW | `blocks[11], blocks[23], blocks[24]` | “Lạ lùng rêu đá, đậm đà thịt chua” / lá đinh lăng | “Lạ lùng rêu đá, đậm đà thịt chua” / đinh lăng leaves | `untranslated_text` | Câu nói dân gian ở blocks[11] không được dịch nghĩa sang tiếng Anh; 'đinh lăng' để nguyên dấu tiếng Việt. | Dịch câu nói dân gian sang tiếng Anh và dùng 'Ming aralia leaves' cho 'lá đinh lăng'. |
| `en` | 🔵 LOW | `headings` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG | (headings có 5 phần tử so với 4 của vi: thêm tiêu đề dịch ở headings[1]) | `array_length_mismatch` | Giữ tiêu đề tiếng Việt ở headings[0] và thêm tiêu đề tiếng Anh ở headings[1]. | Đồng bộ số phần tử headings với bản tiếng Việt. |
| `ja` | 🔵 LOW | `headings` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG | (headings có 5 phần tử so với 4 của vi: thêm tiêu đề dịch ở headings[1]) | `array_length_mismatch` | Giữ tiêu đề tiếng Việt ở headings[0] và thêm tiêu đề tiếng Nhật ở headings[1]. | Đồng bộ số phần tử headings với bản tiếng Việt. |
| `ko` | 🔵 LOW | `headings` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG | (headings có 5 phần tử so với 4 của vi: thêm tiêu đề dịch ở headings[1]) | `array_length_mismatch` | Giữ tiêu đề tiếng Việt ở headings[0] và thêm tiêu đề tiếng Hàn ở headings[1]. | Đồng bộ số phần tử headings với bản tiếng Việt. |
| `zh` | 🔵 LOW | `headings` | THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG | (headings có 5 phần tử so với 4 của vi: thêm tiêu đề dịch ở headings[1]) | `array_length_mismatch` | Giữ tiêu đề tiếng Việt ở headings[0] và thêm tiêu đề tiếng Trung ở headings[1]. | Đồng bộ số phần tử headings với bản tiếng Việt. |
