# Báo cáo Chuỗi Tiếng Việt Hardcode trong JS Chunks (Client-side)

- **Website**: `https://v3-deepculture.vercel.app`
- **Thời gian tổng hợp**: 2026-12-29 12:36:16 +07
- **Nguồn trích xuất**: `data/chunks/*.js` qua [`scripts/scan_js_chunks.py`](../scripts/scan_js_chunks.py) (đã lọc bỏ tên ngôn ngữ, danh sách 63 tỉnh/thành đơn lẻ và bản dịch CJK có tên riêng tiếng Việt).
- **Tổng số chuỗi tiếng Việt hardcode thật cần đưa vào i18n**: **`248` chuỗi** trên **`6` route**.

> **Ảnh hưởng**: Các chuỗi dưới đây được viết cứng trực tiếp trong code frontend (không đi qua `messages` i18n), nên khi mở 7 ngôn ngữ khác (`en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`) giao diện vẫn hiển thị nguyên tiếng Việt.

## 1. Tổng quan theo Route

| # | Route | File Next.js dự kiến | URL kiểm tra nhanh (EN) | File JS Chunk | Số chuỗi |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | `/` | `app/[locale]/page.tsx` | https://v3-deepculture.vercel.app/en | `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js` | **107** |
| 2 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | https://v3-deepculture.vercel.app/en/cong-dong | `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js` | **68** |
| 3 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | https://v3-deepculture.vercel.app/en/dong-chay-thoi-gian | `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js` | **63** |
| 4 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | https://v3-deepculture.vercel.app/en/cong-dong/khoanh-khac | `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js` | **7** |
| 5 | `/ke-chuyen/bai-viet/[slug]` | `app/[locale]/ke-chuyen/bai-viet/[slug]/page.tsx` | https://v3-deepculture.vercel.app/en/ke-chuyen | `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js` | **2** |
| 6 | `/chat` | `app/[locale]/chat/page.tsx` | https://v3-deepculture.vercel.app/en/chat | `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js` | **1** |

### Các chunk không có lỗi hardcode UI (chỉ chứa tên ngôn ngữ)

| Route | File JS Chunk | Ghi chú |
| :--- | :--- | :--- |
| `/layout` | `_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`1` mục) |
| `/not-found` | `_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`16` mục) |
| `/tet-viet-2027` | `_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`16` mục) |

## 2. Bảng chi tiết từng chuỗi Hardcode cần sửa

### Route `/` — `107` chuỗi
- **Route áp dụng**: `/<locale>` (ví dụ: https://v3-deepculture.vercel.app/en)
- **File Next.js dự kiến**: `app/[locale]/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/` | `app/[locale]/page.tsx` | " đang phát triển. | Thông báo / Toast / Trạng thái UI |
| 2 | `/` | `app/[locale]/page.tsx` | (gồm Côn Đảo) | Tiêu đề / Nhãn hiển thị UI |
| 3 | `/` | `app/[locale]/page.tsx` | (gồm Phú Quốc) | Tiêu đề / Nhãn hiển thị UI |
| 4 | `/` | `app/[locale]/page.tsx` | (gồm QĐ. Hoàng Sa) | Tiêu đề / Nhãn hiển thị UI |
| 5 | `/` | `app/[locale]/page.tsx` | (gồm QĐ. Trường Sa) | Tiêu đề / Nhãn hiển thị UI |
| 6 | `/` | `app/[locale]/page.tsx` | 467+ công trình kiến trúc & lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 7 | `/` | `app/[locale]/page.tsx` | Biểu tượng Thủ đô Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 8 | `/` | `app/[locale]/page.tsx` | Biểu tượng giao thương đa văn hóa Việt - Nhật - Hoa tại thương cảng Hội An suốt hơn 400 năm lịch sử. | Đoạn mô tả nội dung / di sản |
| 9 | `/` | `app/[locale]/page.tsx` | Biểu tượng nghìn năm văn hiến | Tiêu đề / Nhãn hiển thị UI |
| 10 | `/` | `app/[locale]/page.tsx` | Bê tông cốt thép, rèm hoa đá cách điệu đốt trúc | Tiêu đề / Nhãn hiển thị UI |
| 11 | `/` | `app/[locale]/page.tsx` | Bảo tồn nguyên vẹn, di sản UNESCO | Tiêu đề / Nhãn hiển thị UI |
| 12 | `/` | `app/[locale]/page.tsx` | Bức tranh đa sắc 54 dân tộc anh em | Tiêu đề / Nhãn hiển thị UI |
| 13 | `/` | `app/[locale]/page.tsx` | Chiều dài 18m bắc qua lạch nước Hoài Giang | Tiêu đề / Nhãn hiển thị UI |
| 14 | `/` | `app/[locale]/page.tsx` | Chiều dài mặt chính ~58m, lầu Ngũ Phụng hai tầng | Tiêu đề / Nhãn hiển thị UI |
| 15 | `/` | `app/[locale]/page.tsx` | Chùa Cầu | Tiêu đề / Nhãn hiển thị UI |
| 16 | `/` | `app/[locale]/page.tsx` | Các loại hình nghệ thuật trình diễn cổ truyền và di sản phi vật thể được UNESCO vinh danh. | Đoạn mô tả nội dung / di sản |
| 17 | `/` | `app/[locale]/page.tsx` | Cố đô Hoa Lư và quần thể danh thắng Tràng An đậm dấu ấn lịch sử ngàn năm. | Đoạn mô tả nội dung / di sản |
| 18 | `/` | `app/[locale]/page.tsx` | Cổng chính phía Nam của Hoàng thành Huế, nơi diễn ra những nghi lễ trọng đại nhất của vương triều Nguyễn và chứng nhân lịch sử năm 1945. | Đoạn mô tả nội dung / di sản |
| 19 | `/` | `app/[locale]/page.tsx` | Cụm tháp Hưng Thạnh nằm giữa lòng Quy Nhơn, nổi bật với cấu trúc hai ngọn tháp song hành cùng phù điêu đá sa thạch tinh xảo của vương quốc Chăm Pa. | Đoạn mô tả nội dung / di sản |
| 20 | `/` | `app/[locale]/page.tsx` | Di tích quốc gia đặc biệt | Tiêu đề / Nhãn hiển thị UI |
| 21 | `/` | `app/[locale]/page.tsx` | Dinh Độc Lập | Tiêu đề / Nhãn hiển thị UI |
| 22 | `/` | `app/[locale]/page.tsx` | Diện mạo hiện nay | Tiêu đề / Nhãn hiển thị UI |
| 23 | `/` | `app/[locale]/page.tsx` | Diện mạo sau trùng tu | Tiêu đề / Nhãn hiển thị UI |
| 24 | `/` | `app/[locale]/page.tsx` | Diện tích xây dựng 4.500 m², cao 26m | Tiêu đề / Nhãn hiển thị UI |
| 25 | `/` | `app/[locale]/page.tsx` | Gia Lai (Quy Nhơn) | Tiêu đề / Nhãn hiển thị UI |
| 26 | `/` | `app/[locale]/page.tsx` | Gác Khuê Văn tựa ngôi sao Khuê tỏa sáng đạo học, kết tinh tư tưởng trọng hiền tài trong quần thể Văn Miếu - Quốc Tử Giám. | Đoạn mô tả nội dung / di sản |
| 27 | `/` | `app/[locale]/page.tsx` | Gạch nung Chăm Pa, đá sa thạch | Tiêu đề / Nhãn hiển thị UI |
| 28 | `/` | `app/[locale]/page.tsx` | Gốm sứ, lụa tơ tằm, tranh dân gian, đúc đồng và những bàn tay nghệ nhân giữ lửa di sản. | Đoạn mô tả nội dung / di sản |
| 29 | `/` | `app/[locale]/page.tsx` | Gồm tám mái hai tầng, vuông vắn kiểu chồng diêm | Tiêu đề / Nhãn hiển thị UI |
| 30 | `/` | `app/[locale]/page.tsx` | Gỗ lim, trụ đá, mái ngói âm dương | Tiêu đề / Nhãn hiển thị UI |
| 31 | `/` | `app/[locale]/page.tsx` | Gỗ sơn son thếp vàng, gạch Bát Tràng | Tiêu đề / Nhãn hiển thị UI |
| 32 | `/` | `app/[locale]/page.tsx` | Hình ảnh văn hoá | Tiêu đề / Nhãn hiển thị UI |
| 33 | `/` | `app/[locale]/page.tsx` | Hương vị di sản & mỹ vị ba miền | Tiêu đề / Nhãn hiển thị UI |
| 34 | `/` | `app/[locale]/page.tsx` | Hệ thống đền đài, lăng tẩm, thành lũy và kiến trúc cổ mang đậm dấu ấn các triều đại Việt Nam. | Đoạn mô tả nội dung / di sản |
| 35 | `/` | `app/[locale]/page.tsx` | Hồ sơ văn hoá | Tiêu đề / Nhãn hiển thị UI |
| 36 | `/` | `app/[locale]/page.tsx` | Hội An xưa | Tiêu đề / Nhãn hiển thị UI |
| 37 | `/` | `app/[locale]/page.tsx` | Kho tàng hiện vật & ký ức lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 38 | `/` | `app/[locale]/page.tsx` | Khuê Văn Các | Tiêu đề / Nhãn hiển thị UI |
| 39 | `/` | `app/[locale]/page.tsx` | Không gian bảo tồn hiện nay | Tiêu đề / Nhãn hiển thị UI |
| 40 | `/` | `app/[locale]/page.tsx` | Không gian cồng chiêng Tây Nguyên hòa quyện cùng tháp cổ Chăm Pa ven biển. | Đoạn mô tả nội dung / di sản |
| 41 | `/` | `app/[locale]/page.tsx` | Không gian hội hè & nghi lễ truyền thống | Tiêu đề / Nhãn hiển thị UI |
| 42 | `/` | `app/[locale]/page.tsx` | Kiến trúc Hiện đại Việt Nam, 1962-1966 | Tiêu đề / Nhãn hiển thị UI |
| 43 | `/` | `app/[locale]/page.tsx` | Kết hợp công nghệ số hóa, tái hiện dòng chảy thời gian và kể chuyện đa phương tiện cho thế hệ mới. | Đoạn mô tả nội dung / di sản |
| 44 | `/` | `app/[locale]/page.tsx` | Lưu giữ bảo vật quốc gia, cổ vật khảo cổ và câu chuyện dựng nước, giữ nước hào hùng. | Đoạn mô tả nội dung / di sản |
| 45 | `/` | `app/[locale]/page.tsx` | Miền đất biên viễn hữu tình gồm đảo ngọc Phú Quốc, đậm bản sắc văn hóa sông nước và hải đảo. | Đoạn mô tả nội dung / di sản |
| 46 | `/` | `app/[locale]/page.tsx` | Miền đất địa linh nhân kiệt với dân ca ví, giặm và nhiều di tích lịch sử cách mạng. | Đoạn mô tả nội dung / di sản |
| 47 | `/` | `app/[locale]/page.tsx` | Nghệ thuật chế biến bánh chưng, cốm làng Vòng, ẩm thực cung đình và phong vị từng miền đất. | Đoạn mô tả nội dung / di sản |
| 48 | `/` | `app/[locale]/page.tsx` | Ngôn ngữ, thổ cẩm, nhạc cụ và tri thức bản địa giàu bản sắc từ vùng cao đến hải đảo. | Đoạn mô tả nội dung / di sản |
| 49 | `/` | `app/[locale]/page.tsx` | Ngọ Môn | Tiêu đề / Nhãn hiển thị UI |
| 50 | `/` | `app/[locale]/page.tsx` | Những mùa lễ hội dân gian, rước kiệu và sinh hoạt tín ngưỡng đặc sắc trải dài ba miền. | Đoạn mô tả nội dung / di sản |
| 51 | `/` | `app/[locale]/page.tsx` | Nếp sống, phong tục & trang phục Việt | Tiêu đề / Nhãn hiển thị UI |
| 52 | `/` | `app/[locale]/page.tsx` | Quay lại xem ảnh đối chiếu của | Nút bấm / Nhãn thao tác UI |
| 53 | `/` | `app/[locale]/page.tsx` | Quần thể Di tích Cố đô Huế | Tiêu đề / Nhãn hiển thị UI |
| 54 | `/` | `app/[locale]/page.tsx` | Quần đảo Hoàng Sa | Tiêu đề / Nhãn hiển thị UI |
| 55 | `/` | `app/[locale]/page.tsx` | Quần đảo Trường Sa | Tiêu đề / Nhãn hiển thị UI |
| 56 | `/` | `app/[locale]/page.tsx` | QĐ Hoàng Sa | Tiêu đề / Nhãn hiển thị UI |
| 57 | `/` | `app/[locale]/page.tsx` | QĐ Trường Sa | Tiêu đề / Nhãn hiển thị UI |
| 58 | `/` | `app/[locale]/page.tsx` | So sánh xưa và nay của | Nút bấm / Nhãn thao tác UI |
| 59 | `/` | `app/[locale]/page.tsx` | Thiết kế bởi kiến trúc sư Ngô Viết Thụ, kết hợp hài hòa giữa triết lý phương Đông cổ điển và ngôn ngữ kiến trúc hiện đại. | Đoạn mô tả nội dung / di sản |
| 60 | `/` | `app/[locale]/page.tsx` | Thuộc TP. Hồ Chí Minh | Tiêu đề / Nhãn hiển thị UI |
| 61 | `/` | `app/[locale]/page.tsx` | Thuộc TP. Đà Nẵng | Tiêu đề / Nhãn hiển thị UI |
| 62 | `/` | `app/[locale]/page.tsx` | Thuộc tỉnh An Giang | Tiêu đề / Nhãn hiển thị UI |
| 63 | `/` | `app/[locale]/page.tsx` | Thuộc tỉnh Khánh Hòa (Nha Trang) | Tiêu đề / Nhãn hiển thị UI |
| 64 | `/` | `app/[locale]/page.tsx` | Thành phố di sản miền Trung gồm cả quần đảo Hoàng Sa, kết nối Ngũ Hành Sơn và văn hóa biển đảo. | Đoạn mô tả nội dung / di sản |
| 65 | `/` | `app/[locale]/page.tsx` | Tháp Bắc cao khoảng 20m, Tháp Nam cao khoảng 18m | Tiêu đề / Nhãn hiển thị UI |
| 66 | `/` | `app/[locale]/page.tsx` | Tháp Đôi | Tiêu đề / Nhãn hiển thị UI |
| 67 | `/` | `app/[locale]/page.tsx` | Tinh hoa thủ công mỹ nghệ ngàn đời | Tiêu đề / Nhãn hiển thị UI |
| 68 | `/` | `app/[locale]/page.tsx` | Triều Nguyễn, năm 1805 | Tiêu đề / Nhãn hiển thị UI |
| 69 | `/` | `app/[locale]/page.tsx` | Triều Nguyễn, năm 1833 | Tiêu đề / Nhãn hiển thị UI |
| 70 | `/` | `app/[locale]/page.tsx` | Trái tim văn hoá nghìn năm, hội tụ di sản vật thể và phi vật thể đặc sắc. | Đoạn mô tả nội dung / di sản |
| 71 | `/` | `app/[locale]/page.tsx` | Tuồng, chèo, ca trù, nhã nhạc & mỹ thuật | Tiêu đề / Nhãn hiển thị UI |
| 72 | `/` | `app/[locale]/page.tsx` | Tái hiện di sản 3D & tư liệu tương tác | Tiêu đề / Nhãn hiển thị UI |
| 73 | `/` | `app/[locale]/page.tsx` | Tính năng tìm kiếm " | Nút bấm / Nhãn thao tác UI |
| 74 | `/` | `app/[locale]/page.tsx` | Tư liệu kiến trúc thập niên 1960 | Tiêu đề / Nhãn hiển thị UI |
| 75 | `/` | `app/[locale]/page.tsx` | Tư liệu xưa (Thế kỷ XIX-XX) | Tiêu đề / Nhãn hiển thị UI |
| 76 | `/` | `app/[locale]/page.tsx` | Vùng Bắc Trung Bộ | Tiêu đề / Nhãn hiển thị UI |
| 77 | `/` | `app/[locale]/page.tsx` | Vùng Duyên hải Nam Trung Bộ | Tiêu đề / Nhãn hiển thị UI |
| 78 | `/` | `app/[locale]/page.tsx` | Vùng Trung du & Miền núi Bắc Bộ | Tiêu đề / Nhãn hiển thị UI |
| 79 | `/` | `app/[locale]/page.tsx` | Vùng Tây Nam Bộ | Tiêu đề / Nhãn hiển thị UI |
| 80 | `/` | `app/[locale]/page.tsx` | Vùng Tây Nguyên - Duyên hải | Tiêu đề / Nhãn hiển thị UI |
| 81 | `/` | `app/[locale]/page.tsx` | Vùng Đông Nam Bộ | Tiêu đề / Nhãn hiển thị UI |
| 82 | `/` | `app/[locale]/page.tsx` | Vùng đồng bằng sông Hồng | Tiêu đề / Nhãn hiển thị UI |
| 83 | `/` | `app/[locale]/page.tsx` | Văn Miếu Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 84 | `/` | `app/[locale]/page.tsx` | Văn Miếu cuối thế kỷ XIX | Tiêu đề / Nhãn hiển thị UI |
| 85 | `/` | `app/[locale]/page.tsx` | Văn hóa Chăm Pa, Thế kỷ XII-XIII | Tiêu đề / Nhãn hiển thị UI |
| 86 | `/` | `app/[locale]/page.tsx` | Vừa hoàn tất trùng tu tổng thể năm 2024 | Tiêu đề / Nhãn hiển thị UI |
| 87 | `/` | `app/[locale]/page.tsx` | Xem video chuyển cảnh xưa - nay của | Nút bấm / Nhãn thao tác UI |
| 88 | `/` | `app/[locale]/page.tsx` | Xứ trầm hương Nha Trang - Khánh Hòa cùng quần đảo Trường Sa, hội tụ Tháp Bà Ponagar và văn hóa biển đảo. | Đoạn mô tả nội dung / di sản |
| 89 | `/` | `app/[locale]/page.tsx` | bảo tàng & không gian trưng bày | Tiêu đề / Nhãn hiển thị UI |
| 90 | `/` | `app/[locale]/page.tsx` | công trình kiến trúc & lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 91 | `/` | `app/[locale]/page.tsx` | hồ sơ văn hóa dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 92 | `/` | `app/[locale]/page.tsx` | không gian đời sống văn hóa | Tiêu đề / Nhãn hiển thị UI |
| 93 | `/` | `app/[locale]/page.tsx` | loại hình khác: | Tiêu đề / Nhãn hiển thị UI |
| 94 | `/` | `app/[locale]/page.tsx` | loại hình nghệ thuật di sản | Tiêu đề / Nhãn hiển thị UI |
| 95 | `/` | `app/[locale]/page.tsx` | làng nghề thủ công mỹ nghệ | Tiêu đề / Nhãn hiển thị UI |
| 96 | `/` | `app/[locale]/page.tsx` | lễ hội & nghi lễ truyền thống | Tiêu đề / Nhãn hiển thị UI |
| 97 | `/` | `app/[locale]/page.tsx` | nét ẩm thực di sản ba miền | Tiêu đề / Nhãn hiển thị UI |
| 98 | `/` | `app/[locale]/page.tsx` | tư liệu & địa điểm văn hóa số | Tiêu đề / Nhãn hiển thị UI |
| 99 | `/` | `app/[locale]/page.tsx` | Áo dài, phong tục tập quán, kiến trúc nhà ở và nét sinh hoạt cộng đồng đặc trưng từng vùng. | Đoạn mô tả nội dung / di sản |
| 100 | `/` | `app/[locale]/page.tsx` | Đà Nẵng (Phố cổ Hội An) | Tiêu đề / Nhãn hiển thị UI |
| 101 | `/` | `app/[locale]/page.tsx` | Đá thanh, gạch vồ, gỗ lim và ngói lưu ly | Tiêu đề / Nhãn hiển thị UI |
| 102 | `/` | `app/[locale]/page.tsx` | Đô thị phương Nam năng động gồm cả đặc khu Côn Đảo, giao thoa kiến trúc lịch sử và hiện đại. | Đoạn mô tả nội dung / di sản |
| 103 | `/` | `app/[locale]/page.tsx` | Được bảo tồn và trùng tu một phần | Tiêu đề / Nhãn hiển thị UI |
| 104 | `/` | `app/[locale]/page.tsx` | Đại Nội Huế | Tiêu đề / Nhãn hiển thị UI |
| 105 | `/` | `app/[locale]/page.tsx` | Đất Tổ cội nguồn dân tộc với tín ngưỡng thờ cúng Hùng Vương và hát Xoan cổ. | Đoạn mô tả nội dung / di sản |
| 106 | `/` | `app/[locale]/page.tsx` | Đầu thế kỷ XVII | Tiêu đề / Nhãn hiển thị UI |
| 107 | `/` | `app/[locale]/page.tsx` | Ảnh tư liệu lịch sử | Tiêu đề / Nhãn hiển thị UI |

### Route `/cong-dong` — `68` chuỗi
- **Route áp dụng**: `/<locale>/cong-dong` (ví dụ: https://v3-deepculture.vercel.app/en/cong-dong)
- **File Next.js dự kiến**: `app/[locale]/cong-dong/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | (mở trong thẻ mới) | Tiêu đề / Nhãn hiển thị UI |
| 2 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | 54 dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 3 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Bảng xếp hạng Deep Culture | Tiêu đề / Nhãn hiển thị UI |
| 4 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Caption của bạn (tuỳ chọn) | Tiêu đề / Nhãn hiển thị UI |
| 5 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Check-in thành công! Bài viết đang chờ kiểm duyệt. | Thông báo / Toast / Trạng thái UI |
| 6 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chơi ngay | Nút bấm / Nhãn thao tác UI |
| 7 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chơi trực tiếp | Nút bấm / Nhãn thao tác UI |
| 8 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chưa có dữ liệu xếp hạng. | Thông báo / Toast / Trạng thái UI |
| 9 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chưa có khoảnh khắc nào phù hợp với bộ lọc hiện tại. | Thông báo / Toast / Trạng thái UI |
| 10 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chọn ảnh từ thiết bị | Nút bấm / Nhãn thao tác UI |
| 11 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Chụp ảnh cùng địa điểm | Nút bấm / Nhãn thao tác UI |
| 12 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Các bước thực hiện Checkin | Tiêu đề / Nhãn hiển thị UI |
| 13 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Các khoảnh khắc nổi bật | Tiêu đề / Nhãn hiển thị UI |
| 14 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Cập nhật bảng xếp hạng mới nhất từ các thành viên trên Deep Culture | Đoạn mô tả nội dung / di sản |
| 15 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Giải trí | Tiêu đề / Nhãn hiển thị UI |
| 16 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Hòa mình vào không khí Tết cổ truyền ấm cúng bên mái nhà xưa, cùng những chú mèo đáng yêu chuẩn bị đón xuân và khám phá nét đẹp ngày Tết Việt. | Đoạn mô tả nội dung / di sản |
| 17 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Hạng cá nhân của bạn: | Tiêu đề / Nhãn hiển thị UI |
| 18 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Học tiếng Việt cùng Tiếng Việt TV | Tiêu đề / Nhãn hiển thị UI |
| 19 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Hỗ trợ: JPG, PNG (tối đa 10MB) | Tiêu đề / Nhãn hiển thị UI |
| 20 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Khoảnh khắc của bạn đã được ghi nhận và đang chờ kiểm duyệt để hiển thị trên không gian cộng đồng Deep Culture. | Đoạn mô tả nội dung / di sản |
| 21 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Khám phá Tiếng Việt TV | Tiêu đề / Nhãn hiển thị UI |
| 22 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Khám phá Tết cổ truyền và sắc màu 54 dân tộc Việt Nam qua các trò chơi tương tác, chơi trực tiếp ngay trên Deep Culture. | Đoạn mô tả nội dung / di sản |
| 23 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Khám phá trang phục & văn hóa 54 dân tộc Việt Nam | Tiêu đề / Nhãn hiển thị UI |
| 24 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Khám phá trang phục truyền thống và văn hóa đặc sắc của 54 dân tộc Việt Nam, làm nhiệm vụ tương tác và sưu tầm ảnh thật tại các điểm đến di sản. | Đoạn mô tả nội dung / di sản |
| 25 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Không thể gửi check-in lúc này. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 26 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Không thể tải danh sách khoảnh khắc. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 27 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Không tìm thấy địa điểm phù hợp. | Thông báo / Toast / Trạng thái UI |
| 28 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Kéo thả ảnh vào đây | Nút bấm / Nhãn thao tác UI |
| 29 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Ký ức Việt | Tiêu đề / Nhãn hiển thị UI |
| 30 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Mẹo nhỏ: Hãy đảm bảo ảnh rõ nét, có bạn và địa điểm để checkin được xác nhận nhanh chóng nhé! | Đoạn mô tả nội dung / di sản |
| 31 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Nhập caption cho ảnh checkin của bạn | Nút bấm / Nhãn thao tác UI |
| 32 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Những dấu chân khám phá được người dùng chia sẻ | Nút bấm / Nhãn thao tác UI |
| 33 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Nên xoay ngang trên điện thoại để có trải nghiệm tốt nhất | Tiêu đề / Nhãn hiển thị UI |
| 34 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Sum vầy | Tiêu đề / Nhãn hiển thị UI |
| 35 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Sắc Việt · Hành trình 54 dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 36 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Thay đổi ảnh | Nút bấm / Nhãn thao tác UI |
| 37 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tiếng Việt TV (mở trong thẻ mới) | Tiêu đề / Nhãn hiển thị UI |
| 38 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Trang phục | Tiêu đề / Nhãn hiển thị UI |
| 39 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Trò chơi văn hóa Việt | Nút bấm / Nhãn thao tác UI |
| 40 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Trải nghiệm tương tác | Tiêu đề / Nhãn hiển thị UI |
| 41 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Trở về mái nhà thân thương của bà những ngày giáp Tết, tận hưởng không khí sum họp ấm áp bên nồi bánh chưng và những ký ức xuân bình dị. | Đoạn mô tả nội dung / di sản |
| 42 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tìm và chọn địa điểm bạn muốn check-in | Nút bấm / Nhãn thao tác UI |
| 43 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tìm địa điểm cần check-in | Nút bấm / Nhãn thao tác UI |
| 44 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tìm địa điểm cần check-in (tuỳ chọn) | Nút bấm / Nhãn thao tác UI |
| 45 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tải lại | Nút bấm / Nhãn thao tác UI |
| 46 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tải ảnh checkin của bạn | Nút bấm / Nhãn thao tác UI |
| 47 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tải ứng dụng | Nút bấm / Nhãn thao tác UI |
| 48 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tết Nhà Bà | Tiêu đề / Nhãn hiển thị UI |
| 49 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tết Nhà Mèo | Tiêu đề / Nhãn hiển thị UI |
| 50 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Tết cổ truyền | Tiêu đề / Nhãn hiển thị UI |
| 51 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt. | Đoạn mô tả nội dung / di sản |
| 52 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xem khoảnh khắc | Nút bấm / Nhãn thao tác UI |
| 53 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xem trước ảnh | Nút bấm / Nhãn thao tác UI |
| 54 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xem trước ảnh check-in | Nút bấm / Nhãn thao tác UI |
| 55 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xóa bộ lọc | Nút bấm / Nhãn thao tác UI |
| 56 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xóa địa điểm đã chọn | Nút bấm / Nhãn thao tác UI |
| 57 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Xếp | Tiêu đề / Nhãn hiển thị UI |
| 58 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | hạng | Tiêu đề / Nhãn hiển thị UI |
| 59 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang chơi trò chơi | Nút bấm / Nhãn thao tác UI |
| 60 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang lưu check-in... | Tiêu đề / Nhãn hiển thị UI |
| 61 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang tìm kiếm... | Nút bấm / Nhãn thao tác UI |
| 62 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang tải trò chơi... | Thông báo / Toast / Trạng thái UI |
| 63 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang tải ảnh lên... | Thông báo / Toast / Trạng thái UI |
| 64 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đang xử lý... | Thông báo / Toast / Trạng thái UI |
| 65 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Đón xuân rộn ràng cùng gia đình mèo Việt | Tiêu đề / Nhãn hiển thị UI |
| 66 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | điểm di sản | Tiêu đề / Nhãn hiển thị UI |
| 67 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Ảnh check-in di sản | Tiêu đề / Nhãn hiển thị UI |
| 68 | `/cong-dong` | `app/[locale]/cong-dong/page.tsx` | Ảnh check-in sẽ hiển thị ở đây | Tiêu đề / Nhãn hiển thị UI |

### Route `/dong-chay-thoi-gian` — `63` chuỗi
- **Route áp dụng**: `/<locale>/dong-chay-thoi-gian` (ví dụ: https://v3-deepculture.vercel.app/en/dong-chay-thoi-gian)
- **File Next.js dự kiến**: `app/[locale]/dong-chay-thoi-gian/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | - Dòng chảy thời gian \| Deep Culture | Tiêu đề / Nhãn hiển thị UI |
| 2 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | - xưa và nay | Tiêu đề / Nhãn hiển thị UI |
| 3 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Biểu tượng Thủ đô Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 4 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Biểu tượng giao thương đa văn hóa Việt - Nhật - Hoa tại thương cảng Hội An suốt hơn 400 năm lịch sử. | Đoạn mô tả nội dung / di sản |
| 5 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Bê tông cốt thép, rèm hoa đá cách điệu đốt trúc | Tiêu đề / Nhãn hiển thị UI |
| 6 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Bảo tồn nguyên vẹn, di sản UNESCO | Tiêu đề / Nhãn hiển thị UI |
| 7 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Chiều dài 18m bắc qua lạch nước Hoài Giang | Tiêu đề / Nhãn hiển thị UI |
| 8 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Chiều dài hơn 2.290m bắc qua sông Hồng | Tiêu đề / Nhãn hiển thị UI |
| 9 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Chiều dài mặt chính ~58m, lầu Ngũ Phụng hai tầng | Tiêu đề / Nhãn hiển thị UI |
| 10 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Chùa Cầu | Tiêu đề / Nhãn hiển thị UI |
| 11 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Cuối thế kỷ XIX (1877-1880) | Tiêu đề / Nhãn hiển thị UI |
| 12 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Cây cầu thép đầu tiên bắc qua sông Hồng, chứng nhân lịch sử hào hùng của Thủ đô Hà Nội qua ba thế kỷ. | Đoạn mô tả nội dung / di sản |
| 13 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Công trình kiến trúc Roman kết hợp Gothic tiêu biểu giữa trung tâm Sài Gòn với mặt đứng gạch đỏ Marseille không tô trát. | Đoạn mô tả nội dung / di sản |
| 14 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Cầu Long Biên - Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 15 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Cổng chính phía Nam của Hoàng thành Huế, nơi diễn ra những nghi lễ trọng đại nhất của vương triều Nguyễn. | Đoạn mô tả nội dung / di sản |
| 16 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Cụm hai ngọn tháp Chăm Pa cổ kính mang dấu ấn giao thoa kiến trúc Chăm - Khmer tại Quy Nhơn. | Đoạn mô tả nội dung / di sản |
| 17 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Di sản lịch sử đang khai thác và bảo tồn | Tiêu đề / Nhãn hiển thị UI |
| 18 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Di tích quốc gia đặc biệt | Tiêu đề / Nhãn hiển thị UI |
| 19 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Dinh Độc Lập | Tiêu đề / Nhãn hiển thị UI |
| 20 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Diện tích xây dựng 4.500 m², cao 26m | Tiêu đề / Nhãn hiển thị UI |
| 21 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Dài 93m, rộng 35m, hai tháp chuông cao 57,6m | Tiêu đề / Nhãn hiển thị UI |
| 22 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gia Lai (Quy Nhơn) | Tiêu đề / Nhãn hiển thị UI |
| 23 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gác Khuê Văn tựa ngôi sao Khuê tỏa sáng đạo học trong quần thể Văn Miếu - Quốc Tử Giám. | Đoạn mô tả nội dung / di sản |
| 24 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gạch nung Chăm Pa, đá sa thạch | Tiêu đề / Nhãn hiển thị UI |
| 25 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gạch nung, gỗ lim, đá xanh chạm khắc | Tiêu đề / Nhãn hiển thị UI |
| 26 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gạch trần Marseille, đá xanh Biên Hòa, kính màu | Tiêu đề / Nhãn hiển thị UI |
| 27 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gồm tám mái hai tầng, vuông vắn kiểu chồng diêm | Tiêu đề / Nhãn hiển thị UI |
| 28 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gỗ lim, trụ đá, mái ngói âm dương | Tiêu đề / Nhãn hiển thị UI |
| 29 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Gỗ sơn son thếp vàng, gạch Bát Tràng | Tiêu đề / Nhãn hiển thị UI |
| 30 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Khuê Văn Các | Tiêu đề / Nhãn hiển thị UI |
| 31 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Khánh thành năm 1902 | Tiêu đề / Nhãn hiển thị UI |
| 32 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Không thể tải tư liệu dòng chảy thời gian của di sản này. | Thông báo / Toast / Trạng thái UI |
| 33 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Kiến trúc Hiện đại Việt Nam, 1962-1966 | Tiêu đề / Nhãn hiển thị UI |
| 34 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Kết cấu thép dầm công-xôn, trụ đá xây | Tiêu đề / Nhãn hiển thị UI |
| 35 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Ngọ Môn | Tiêu đề / Nhãn hiển thị UI |
| 36 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Nhà thờ Đức Bà Sài Gòn | Tiêu đề / Nhãn hiển thị UI |
| 37 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Quần thể rộng hơn 54.000 m² | Tiêu đề / Nhãn hiển thị UI |
| 38 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Thanh đối chiếu ảnh xưa và nay của | Tiêu đề / Nhãn hiển thị UI |
| 39 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Thiết kế bởi kiến trúc sư Ngô Viết Thụ, kết hợp hài hòa giữa triết lý phương Đông cổ điển và ngôn ngữ kiến trúc hiện đại. | Đoạn mô tả nội dung / di sản |
| 40 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Tháp Bắc cao khoảng 20m, Tháp Nam cao khoảng 18m | Tiêu đề / Nhãn hiển thị UI |
| 41 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Tháp Đôi | Tiêu đề / Nhãn hiển thị UI |
| 42 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Triều Lý, năm 1070 | Tiêu đề / Nhãn hiển thị UI |
| 43 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Triều Nguyễn, năm 1805 | Tiêu đề / Nhãn hiển thị UI |
| 44 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Triều Nguyễn, năm 1833 | Tiêu đề / Nhãn hiển thị UI |
| 45 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Trường đại học đầu tiên của Việt Nam, lưu giữ 82 bia Tiến sĩ - Di sản tư liệu thế giới UNESCO. | Đoạn mô tả nội dung / di sản |
| 46 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Video dòng chảy thời gian - | Tiêu đề / Nhãn hiển thị UI |
| 47 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Vui lòng chọn di sản ở bộ lọc bên trái trước khi | Thông báo / Toast / Trạng thái UI |
| 48 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Văn Miếu - Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 49 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Văn Miếu Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 50 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Văn hóa Chăm Pa, Thế kỷ XII-XIII | Tiêu đề / Nhãn hiển thị UI |
| 51 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Vừa hoàn tất trùng tu tổng thể năm 2024 | Tiêu đề / Nhãn hiển thị UI |
| 52 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Xưa & Nay | Tiêu đề / Nhãn hiển thị UI |
| 53 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đang tải ảnh đối chiếu " | Thông báo / Toast / Trạng thái UI |
| 54 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đang được trùng tu bảo tồn nguyên bản | Tiêu đề / Nhãn hiển thị UI |
| 55 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đà Nẵng (Phố cổ Hội An) | Tiêu đề / Nhãn hiển thị UI |
| 56 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đá thanh, gạch vồ, gỗ lim và ngói lưu ly | Tiêu đề / Nhãn hiển thị UI |
| 57 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đã bỏ lưu " | Thông báo / Toast / Trạng thái UI |
| 58 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đã lưu tư liệu đối chiếu " | Thông báo / Toast / Trạng thái UI |
| 59 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Được bảo tồn và trùng tu một phần | Tiêu đề / Nhãn hiển thị UI |
| 60 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đại Nội Huế | Tiêu đề / Nhãn hiển thị UI |
| 61 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đầu thế kỷ XVII | Tiêu đề / Nhãn hiển thị UI |
| 62 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Đối chiếu toàn màn hình - | Tiêu đề / Nhãn hiển thị UI |
| 63 | `/dong-chay-thoi-gian` | `app/[locale]/dong-chay-thoi-gian/page.tsx` | Độ tin cậy AI: | Tiêu đề / Nhãn hiển thị UI |

### Route `/cong-dong/khoanh-khac` — `7` chuỗi
- **Route áp dụng**: `/<locale>/cong-dong/khoanh-khac` (ví dụ: https://v3-deepculture.vercel.app/en/cong-dong/khoanh-khac)
- **File Next.js dự kiến**: `app/[locale]/cong-dong/khoanh-khac/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Chưa có khoảnh khắc nào phù hợp với bộ lọc hiện tại. | Thông báo / Toast / Trạng thái UI |
| 2 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Không thể tải danh sách khoảnh khắc. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 3 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Những dấu chân khám phá được người dùng chia sẻ | Nút bấm / Nhãn thao tác UI |
| 4 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Phân trang khoảnh khắc | Tiêu đề / Nhãn hiển thị UI |
| 5 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Trang trước | Tiêu đề / Nhãn hiển thị UI |
| 6 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Tất cả khoảnh khắc | Tiêu đề / Nhãn hiển thị UI |
| 7 | `/cong-dong/khoanh-khac` | `app/[locale]/cong-dong/khoanh-khac/page.tsx` | Xóa bộ lọc | Nút bấm / Nhãn thao tác UI |

### Route `/ke-chuyen/bai-viet/[slug]` — `2` chuỗi
- **Route áp dụng**: `/<locale>/ke-chuyen/bai-viet/[slug]` (ví dụ: https://v3-deepculture.vercel.app/en/ke-chuyen)
- **File Next.js dự kiến**: `app/[locale]/ke-chuyen/bai-viet/[slug]/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/ke-chuyen/bai-viet/[slug]` | `app/[locale]/ke-chuyen/bai-viet/[slug]/page.tsx` | Chia sẻ bài viết | Nút bấm / Nhãn thao tác UI |
| 2 | `/ke-chuyen/bai-viet/[slug]` | `app/[locale]/ke-chuyen/bai-viet/[slug]/page.tsx` | phút đọc | Tiêu đề / Nhãn hiển thị UI |

### Route `/chat` — `1` chuỗi
- **Route áp dụng**: `/<locale>/chat` (ví dụ: https://v3-deepculture.vercel.app/en/chat)
- **File Next.js dự kiến**: `app/[locale]/chat/page.tsx`
- **File JS Chunk**: `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js`

| # | Route | File Next.js dự kiến | Chuỗi tiếng Việt bị hardcode | Loại UI |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `/chat` | `app/[locale]/chat/page.tsx` | Chưa có mô tả chi tiết. | Thông báo / Toast / Trạng thái UI |
