# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac`

- **Route:** `/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[14]` | đội nữ binh hộ giá cùng voi trắng, ngựa hồng và ngựa bạch | 백호와 홍마, 백마를 호위하는 여군 부대 | `mistranslation` | Dịch sai 'voi trắng' (bạch tượng) thành '백호' (bạch hổ / hổ trắng). | Sửa '백호와' thành '백상(흰 코끼리)과'. |
| `en` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Lễ hội Đền Hai Bà Trưng... (VI); blocks[4]=Hai Bà Trưng Temple Festival... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Anh và xóa phần tử lặp ở blocks[4]. |
| `en` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Lễ hội Đền Hai Bà Trưng... (VI); headings[1]=Hai Bà Trưng Temple Festival... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Anh. | Thay headings[0] bằng bản dịch tiếng Anh và bỏ phần tử lặp ở headings[1]. |
| `ja` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Lễ hội Đền Hai Bà Trưng... (VI); blocks[4]=ハイバーチュン祠の祭り... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Nhật và xóa phần tử lặp ở blocks[4]. |
| `ja` | 🟡 MEDIUM | `blocks[12]` | mít tinh kỷ niệm ngày Hai Bà Trưng tế cờ khởi nghĩa | チュンチャックが蜂起の旗を掲げた日を記念する集会 | `omission` | Chỉ dịch 'Hai Bà Trưng' thành 'チュンチャック' (Trưng Trắc), bỏ sót Trưng Nhị. | Sửa 'チュンチャック' thành 'ハイバーチュン'. |
| `ja` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Lễ hội Đền Hai Bà Trưng... (VI); headings[1]=ハイバーチュン祠の祭り... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Nhật. | Thay headings[0] bằng bản dịch tiếng Nhật và bỏ phần tử lặp ở headings[1]. |
| `ko` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Lễ hội Đền Hai Bà Trưng... (VI); blocks[4]=하이바쯩 사당 축제... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Hàn và xóa phần tử lặp ở blocks[4]. |
| `ko` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Lễ hội Đền Hai Bà Trưng... (VI); headings[1]=하이바쯩 사당 축제... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Hàn. | Thay headings[0] bằng bản dịch tiếng Hàn và bỏ phần tử lặp ở headings[1]. |
| `zh` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Lễ hội Đền Hai Bà Trưng... (VI); blocks[4]=二征夫人祠庙会... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Trung và xóa phần tử lặp ở blocks[4]. |
| `zh` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Lễ hội Đền Hai Bà Trưng... (VI); headings[1]=二征夫人祠庙会... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Trung. | Thay headings[0] bằng bản dịch tiếng Trung và bỏ phần tử lặp ở headings[1]. |
