# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong`

- **Route:** `/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[12]` | đội Phù Giá cởi trần, đóng khố, đầu chít khăn rìu | 푸 자 청년단, 상체를 드러내고 도포를 입고 머리에 도끼 모양 수건을 두른 채 | `mistranslation` | Dịch sai 'đóng khố' thành '도포를 입고' (mặc áo choàng dài truyền thống Hàn Quốc), mâu thuẫn với 'cởi trần'. | Sửa '도포를 입고' thành '샅바를 두르고'. |
| `zh` | 🟠 HIGH | `blocks[5]` | vùng đất cổ bên bờ bắc sông Đuống | 沱江北岸属于河内市扶董乡的这片古老土地 | `wrong_proper_name` | Dịch sai tên sông 'sông Đuống' thành '沱江' (Sông Đà ở Tây Bắc). Lỗi lặp lại ở description. | Sửa '沱江' thành '漴江' (hoặc '杜江'). |
| `en` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Hội Gióng... (VI); blocks[4]=Phù Đổng Gióng Festival... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Anh và xóa phần tử lặp ở blocks[4]. |
| `en` | 🟡 MEDIUM | `blocks[12]` | phường hát múa Ải Lao thôn Hội Xuyên cầm sênh tre, cần câu trúc | the Ải Lao singing and dancing troupe from Hội Xuyên Village carrying bamboo flutes and fishing rods | `mistranslation` | Dịch sai 'sênh tre' (nhạc cụ gõ/phách bằng tre) thành 'bamboo flutes' (sáo trúc). | Sửa 'bamboo flutes' thành 'bamboo clappers'. |
| `en` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Hội Gióng... (VI); headings[1]=Phù Đổng Gióng Festival... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Anh. | Thay headings[0] bằng bản dịch tiếng Anh và bỏ phần tử lặp ở headings[1]. |
| `ja` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Hội Gióng... (VI); blocks[4]=フー・ドン・ゾン祭り... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Nhật và xóa phần tử lặp ở blocks[4]. |
| `ja` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Hội Gióng... (VI); headings[1]=フー・ドン・ゾン祭り... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Nhật. | Thay headings[0] bằng bản dịch tiếng Nhật và bỏ phần tử lặp ở headings[1]. |
| `ko` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Hội Gióng... (VI); blocks[4]=푸동 지엉 축제... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Hàn và xóa phần tử lặp ở blocks[4]. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | cầm sênh tre, cần câu trúc | 대나무 생황과 대나무 낚싯대로 | `mistranslation` | Dịch sai 'sênh tre' (phách tre) thành '대나무 생황' (khèn/sanh làm bằng tre). | Sửa '대나무 생황' thành '대나무 박(sênh tre)'. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Tại xã Phù Đổng, thành phố Hà Nội hiện nay | 현재 하노이시 푸동社에서는 | `mixed_script` | Trộn chữ Hán '社' vào giữa câu tiếng Hàn ('푸동社'). | Sửa '푸동社' thành '푸동 사'. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | tham gia vào các vai Phù Giá, Phường Áo đỏ hay cô Tướng | Phù Giá, Phường Áo đỏ, cô Tướng 역할에 적극적으로 참여함으로써 | `untranslated_term` | Sót cụm từ tiếng Việt 'Phù Giá, Phường Áo đỏ, cô Tướng' trong câu tiếng Hàn (đoạn trên đã dịch). | Thay bằng '푸 자, 홍의방, 여장' cho nhất quán với blocks[12]. |
| `ko` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Hội Gióng... (VI); headings[1]=푸동 지엉 축제... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Hàn. | Thay headings[0] bằng bản dịch tiếng Hàn và bỏ phần tử lặp ở headings[1]. |
| `zh` | 🟡 MEDIUM | `blocks` | blocks (20 phần tử) | blocks[2]=Hội Gióng... (VI); blocks[4]=扶董祠庙会... | `array_mismatch` | Thừa 1 phần tử (21 vs 20): blocks[2] giữ nguyên H1 tiếng Việt và chèn thêm bản dịch ở blocks[4]. | Dịch blocks[2] sang tiếng Trung và xóa phần tử lặp ở blocks[4]. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | phường hát múa Ải Lao... cầm sênh tre | 手持竹笙和竹钓竿歌颂圣者功德的Ải Lao歌舞坊 | `mistranslation` | Dịch sai 'sênh tre' (phách tre) thành '竹笙' (khèn/sanh), đồng thời để sót chữ Việt 'Ải Lao'. | Sửa '竹笙' thành '竹板' và 'Ải Lao' thành '哀牢'. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Miếu Ban cùng Vườn Cà | 庙与茄园 | `omission` | Bỏ sót tên riêng 'Ban' của 'Miếu Ban', chỉ dịch chung là '庙'. | Sửa '庙与茄园' thành '班庙与茄园'. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | hai bãi diễn trận dọc triền đê là Soi Bia và Đống Đàm | 沿堤岸分布的两处演阵场——Soi Bia和Đống Đàm | `untranslated_term` | Sót chữ Latin tiếng Việt có dấu 'Soi Bia', 'Đống Đàm' trong câu tiếng Trung (lặp lại ở blocks[14]). | Chuyển sang phiên âm chữ Hán tương ứng. |
| `zh` | 🟡 MEDIUM | `headings` | headings (4 phần tử) | headings[0]=Hội Gióng... (VI); headings[1]=扶董祠庙会... | `array_mismatch` | Thừa 1 phần tử (5 vs 4): headings[0] giữ nguyên H1 tiếng Việt và headings[1] lặp lại tiêu đề đã dịch tiếng Trung. | Thay headings[0] bằng bản dịch tiếng Trung và bỏ phần tử lặp ở headings[1]. |
