# Báo cáo Chuỗi Tiếng Việt Hardcode trong JS Chunks (Client-side)

- **Website**: `https://v3-deepculture.vercel.app`
- **Thời gian tổng hợp**: 2026-12-29 12:32:36 +07
- **Nguồn trích xuất**: `data/chunks/*.js` qua [`scripts/scan_js_chunks.py`](../scripts/scan_js_chunks.py) (đã lọc bỏ tên ngôn ngữ, danh sách 63 tỉnh/thành đơn lẻ và bản dịch CJK có tên riêng tiếng Việt).
- **Tổng số chuỗi tiếng Việt hardcode thật cần đưa vào i18n**: **`248` chuỗi** trên **`6` trang/route**.

> **Ảnh hưởng**: Các chuỗi dưới đây được viết cứng trực tiếp trong bundle JavaScript phía client (không lấy từ `messages` i18n), nên khi người dùng chuyển sang 7 ngôn ngữ khác (`en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`) giao diện vẫn hiển thị nguyên tiếng Việt.

## 1. Tổng quan theo Route

| # | Route | File JS Chunk | Số chuỗi hardcode |
| :---: | :--- | :--- | :---: |
| 1 | `/` | `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js` | **107** |
| 2 | `/cong-dong` | `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js` | **68** |
| 3 | `/dong-chay-thoi-gian` | `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js` | **63** |
| 4 | `/cong-dong/khoanh-khac` | `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js` | **7** |
| 5 | `/ke-chuyen/bai-viet/[slug]` | `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js` | **2** |
| 6 | `/chat` | `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js` | **1** |

### Các chunk chỉ chứa tên ngôn ngữ / danh sách tỉnh thành (không phải lỗi hardcode UI)

| Route | File JS Chunk | Ghi chú |
| :--- | :--- | :--- |
| `/layout` | `_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`1` mục) |
| `/not-found` | `_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`16` mục) |
| `/tet-viet-2027` | `_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js` | Chỉ chứa tên ngôn ngữ trong language switcher (`16` mục) |

## 2. Bảng chi tiết từng chuỗi Hardcode cần sửa

### Route `/` — `107` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | " đang phát triển. | Thông báo / Toast / Trạng thái UI |
| 2 | (gồm Côn Đảo) | Tiêu đề / Nhãn hiển thị UI |
| 3 | (gồm Phú Quốc) | Tiêu đề / Nhãn hiển thị UI |
| 4 | (gồm QĐ. Hoàng Sa) | Tiêu đề / Nhãn hiển thị UI |
| 5 | (gồm QĐ. Trường Sa) | Tiêu đề / Nhãn hiển thị UI |
| 6 | 467+ công trình kiến trúc & lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 7 | Biểu tượng Thủ đô Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 8 | Biểu tượng giao thương đa văn hóa Việt - Nhật - Hoa tại thương cảng Hội An suốt hơn 400 năm lịch sử. | Đoạn mô tả nội dung / di sản |
| 9 | Biểu tượng nghìn năm văn hiến | Tiêu đề / Nhãn hiển thị UI |
| 10 | Bê tông cốt thép, rèm hoa đá cách điệu đốt trúc | Tiêu đề / Nhãn hiển thị UI |
| 11 | Bảo tồn nguyên vẹn, di sản UNESCO | Tiêu đề / Nhãn hiển thị UI |
| 12 | Bức tranh đa sắc 54 dân tộc anh em | Tiêu đề / Nhãn hiển thị UI |
| 13 | Chiều dài 18m bắc qua lạch nước Hoài Giang | Tiêu đề / Nhãn hiển thị UI |
| 14 | Chiều dài mặt chính ~58m, lầu Ngũ Phụng hai tầng | Tiêu đề / Nhãn hiển thị UI |
| 15 | Chùa Cầu | Tiêu đề / Nhãn hiển thị UI |
| 16 | Các loại hình nghệ thuật trình diễn cổ truyền và di sản phi vật thể được UNESCO vinh danh. | Đoạn mô tả nội dung / di sản |
| 17 | Cố đô Hoa Lư và quần thể danh thắng Tràng An đậm dấu ấn lịch sử ngàn năm. | Đoạn mô tả nội dung / di sản |
| 18 | Cổng chính phía Nam của Hoàng thành Huế, nơi diễn ra những nghi lễ trọng đại nhất của vương triều Nguyễn và chứng nhân lịch sử năm 1945. | Đoạn mô tả nội dung / di sản |
| 19 | Cụm tháp Hưng Thạnh nằm giữa lòng Quy Nhơn, nổi bật với cấu trúc hai ngọn tháp song hành cùng phù điêu đá sa thạch tinh xảo của vương quốc Chăm Pa. | Đoạn mô tả nội dung / di sản |
| 20 | Di tích quốc gia đặc biệt | Tiêu đề / Nhãn hiển thị UI |
| 21 | Dinh Độc Lập | Tiêu đề / Nhãn hiển thị UI |
| 22 | Diện mạo hiện nay | Tiêu đề / Nhãn hiển thị UI |
| 23 | Diện mạo sau trùng tu | Tiêu đề / Nhãn hiển thị UI |
| 24 | Diện tích xây dựng 4.500 m², cao 26m | Tiêu đề / Nhãn hiển thị UI |
| 25 | Gia Lai (Quy Nhơn) | Tiêu đề / Nhãn hiển thị UI |
| 26 | Gác Khuê Văn tựa ngôi sao Khuê tỏa sáng đạo học, kết tinh tư tưởng trọng hiền tài trong quần thể Văn Miếu - Quốc Tử Giám. | Đoạn mô tả nội dung / di sản |
| 27 | Gạch nung Chăm Pa, đá sa thạch | Tiêu đề / Nhãn hiển thị UI |
| 28 | Gốm sứ, lụa tơ tằm, tranh dân gian, đúc đồng và những bàn tay nghệ nhân giữ lửa di sản. | Đoạn mô tả nội dung / di sản |
| 29 | Gồm tám mái hai tầng, vuông vắn kiểu chồng diêm | Tiêu đề / Nhãn hiển thị UI |
| 30 | Gỗ lim, trụ đá, mái ngói âm dương | Tiêu đề / Nhãn hiển thị UI |
| 31 | Gỗ sơn son thếp vàng, gạch Bát Tràng | Tiêu đề / Nhãn hiển thị UI |
| 32 | Hình ảnh văn hoá | Tiêu đề / Nhãn hiển thị UI |
| 33 | Hương vị di sản & mỹ vị ba miền | Tiêu đề / Nhãn hiển thị UI |
| 34 | Hệ thống đền đài, lăng tẩm, thành lũy và kiến trúc cổ mang đậm dấu ấn các triều đại Việt Nam. | Đoạn mô tả nội dung / di sản |
| 35 | Hồ sơ văn hoá | Tiêu đề / Nhãn hiển thị UI |
| 36 | Hội An xưa | Tiêu đề / Nhãn hiển thị UI |
| 37 | Kho tàng hiện vật & ký ức lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 38 | Khuê Văn Các | Tiêu đề / Nhãn hiển thị UI |
| 39 | Không gian bảo tồn hiện nay | Tiêu đề / Nhãn hiển thị UI |
| 40 | Không gian cồng chiêng Tây Nguyên hòa quyện cùng tháp cổ Chăm Pa ven biển. | Đoạn mô tả nội dung / di sản |
| 41 | Không gian hội hè & nghi lễ truyền thống | Tiêu đề / Nhãn hiển thị UI |
| 42 | Kiến trúc Hiện đại Việt Nam, 1962-1966 | Tiêu đề / Nhãn hiển thị UI |
| 43 | Kết hợp công nghệ số hóa, tái hiện dòng chảy thời gian và kể chuyện đa phương tiện cho thế hệ mới. | Đoạn mô tả nội dung / di sản |
| 44 | Lưu giữ bảo vật quốc gia, cổ vật khảo cổ và câu chuyện dựng nước, giữ nước hào hùng. | Đoạn mô tả nội dung / di sản |
| 45 | Miền đất biên viễn hữu tình gồm đảo ngọc Phú Quốc, đậm bản sắc văn hóa sông nước và hải đảo. | Đoạn mô tả nội dung / di sản |
| 46 | Miền đất địa linh nhân kiệt với dân ca ví, giặm và nhiều di tích lịch sử cách mạng. | Đoạn mô tả nội dung / di sản |
| 47 | Nghệ thuật chế biến bánh chưng, cốm làng Vòng, ẩm thực cung đình và phong vị từng miền đất. | Đoạn mô tả nội dung / di sản |
| 48 | Ngôn ngữ, thổ cẩm, nhạc cụ và tri thức bản địa giàu bản sắc từ vùng cao đến hải đảo. | Đoạn mô tả nội dung / di sản |
| 49 | Ngọ Môn | Tiêu đề / Nhãn hiển thị UI |
| 50 | Những mùa lễ hội dân gian, rước kiệu và sinh hoạt tín ngưỡng đặc sắc trải dài ba miền. | Đoạn mô tả nội dung / di sản |
| 51 | Nếp sống, phong tục & trang phục Việt | Tiêu đề / Nhãn hiển thị UI |
| 52 | Quay lại xem ảnh đối chiếu của | Nút bấm / Nhãn thao tác UI |
| 53 | Quần thể Di tích Cố đô Huế | Tiêu đề / Nhãn hiển thị UI |
| 54 | Quần đảo Hoàng Sa | Tiêu đề / Nhãn hiển thị UI |
| 55 | Quần đảo Trường Sa | Tiêu đề / Nhãn hiển thị UI |
| 56 | QĐ Hoàng Sa | Tiêu đề / Nhãn hiển thị UI |
| 57 | QĐ Trường Sa | Tiêu đề / Nhãn hiển thị UI |
| 58 | So sánh xưa và nay của | Nút bấm / Nhãn thao tác UI |
| 59 | Thiết kế bởi kiến trúc sư Ngô Viết Thụ, kết hợp hài hòa giữa triết lý phương Đông cổ điển và ngôn ngữ kiến trúc hiện đại. | Đoạn mô tả nội dung / di sản |
| 60 | Thuộc TP. Hồ Chí Minh | Tiêu đề / Nhãn hiển thị UI |
| 61 | Thuộc TP. Đà Nẵng | Tiêu đề / Nhãn hiển thị UI |
| 62 | Thuộc tỉnh An Giang | Tiêu đề / Nhãn hiển thị UI |
| 63 | Thuộc tỉnh Khánh Hòa (Nha Trang) | Tiêu đề / Nhãn hiển thị UI |
| 64 | Thành phố di sản miền Trung gồm cả quần đảo Hoàng Sa, kết nối Ngũ Hành Sơn và văn hóa biển đảo. | Đoạn mô tả nội dung / di sản |
| 65 | Tháp Bắc cao khoảng 20m, Tháp Nam cao khoảng 18m | Tiêu đề / Nhãn hiển thị UI |
| 66 | Tháp Đôi | Tiêu đề / Nhãn hiển thị UI |
| 67 | Tinh hoa thủ công mỹ nghệ ngàn đời | Tiêu đề / Nhãn hiển thị UI |
| 68 | Triều Nguyễn, năm 1805 | Tiêu đề / Nhãn hiển thị UI |
| 69 | Triều Nguyễn, năm 1833 | Tiêu đề / Nhãn hiển thị UI |
| 70 | Trái tim văn hoá nghìn năm, hội tụ di sản vật thể và phi vật thể đặc sắc. | Đoạn mô tả nội dung / di sản |
| 71 | Tuồng, chèo, ca trù, nhã nhạc & mỹ thuật | Tiêu đề / Nhãn hiển thị UI |
| 72 | Tái hiện di sản 3D & tư liệu tương tác | Tiêu đề / Nhãn hiển thị UI |
| 73 | Tính năng tìm kiếm " | Nút bấm / Nhãn thao tác UI |
| 74 | Tư liệu kiến trúc thập niên 1960 | Tiêu đề / Nhãn hiển thị UI |
| 75 | Tư liệu xưa (Thế kỷ XIX-XX) | Tiêu đề / Nhãn hiển thị UI |
| 76 | Vùng Bắc Trung Bộ | Tiêu đề / Nhãn hiển thị UI |
| 77 | Vùng Duyên hải Nam Trung Bộ | Tiêu đề / Nhãn hiển thị UI |
| 78 | Vùng Trung du & Miền núi Bắc Bộ | Tiêu đề / Nhãn hiển thị UI |
| 79 | Vùng Tây Nam Bộ | Tiêu đề / Nhãn hiển thị UI |
| 80 | Vùng Tây Nguyên - Duyên hải | Tiêu đề / Nhãn hiển thị UI |
| 81 | Vùng Đông Nam Bộ | Tiêu đề / Nhãn hiển thị UI |
| 82 | Vùng đồng bằng sông Hồng | Tiêu đề / Nhãn hiển thị UI |
| 83 | Văn Miếu Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 84 | Văn Miếu cuối thế kỷ XIX | Tiêu đề / Nhãn hiển thị UI |
| 85 | Văn hóa Chăm Pa, Thế kỷ XII-XIII | Tiêu đề / Nhãn hiển thị UI |
| 86 | Vừa hoàn tất trùng tu tổng thể năm 2024 | Tiêu đề / Nhãn hiển thị UI |
| 87 | Xem video chuyển cảnh xưa - nay của | Nút bấm / Nhãn thao tác UI |
| 88 | Xứ trầm hương Nha Trang - Khánh Hòa cùng quần đảo Trường Sa, hội tụ Tháp Bà Ponagar và văn hóa biển đảo. | Đoạn mô tả nội dung / di sản |
| 89 | bảo tàng & không gian trưng bày | Tiêu đề / Nhãn hiển thị UI |
| 90 | công trình kiến trúc & lịch sử | Tiêu đề / Nhãn hiển thị UI |
| 91 | hồ sơ văn hóa dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 92 | không gian đời sống văn hóa | Tiêu đề / Nhãn hiển thị UI |
| 93 | loại hình khác: | Tiêu đề / Nhãn hiển thị UI |
| 94 | loại hình nghệ thuật di sản | Tiêu đề / Nhãn hiển thị UI |
| 95 | làng nghề thủ công mỹ nghệ | Tiêu đề / Nhãn hiển thị UI |
| 96 | lễ hội & nghi lễ truyền thống | Tiêu đề / Nhãn hiển thị UI |
| 97 | nét ẩm thực di sản ba miền | Tiêu đề / Nhãn hiển thị UI |
| 98 | tư liệu & địa điểm văn hóa số | Tiêu đề / Nhãn hiển thị UI |
| 99 | Áo dài, phong tục tập quán, kiến trúc nhà ở và nét sinh hoạt cộng đồng đặc trưng từng vùng. | Đoạn mô tả nội dung / di sản |
| 100 | Đà Nẵng (Phố cổ Hội An) | Tiêu đề / Nhãn hiển thị UI |
| 101 | Đá thanh, gạch vồ, gỗ lim và ngói lưu ly | Tiêu đề / Nhãn hiển thị UI |
| 102 | Đô thị phương Nam năng động gồm cả đặc khu Côn Đảo, giao thoa kiến trúc lịch sử và hiện đại. | Đoạn mô tả nội dung / di sản |
| 103 | Được bảo tồn và trùng tu một phần | Tiêu đề / Nhãn hiển thị UI |
| 104 | Đại Nội Huế | Tiêu đề / Nhãn hiển thị UI |
| 105 | Đất Tổ cội nguồn dân tộc với tín ngưỡng thờ cúng Hùng Vương và hát Xoan cổ. | Đoạn mô tả nội dung / di sản |
| 106 | Đầu thế kỷ XVII | Tiêu đề / Nhãn hiển thị UI |
| 107 | Ảnh tư liệu lịch sử | Tiêu đề / Nhãn hiển thị UI |

### Route `/cong-dong` — `68` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | (mở trong thẻ mới) | Tiêu đề / Nhãn hiển thị UI |
| 2 | 54 dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 3 | Bảng xếp hạng Deep Culture | Tiêu đề / Nhãn hiển thị UI |
| 4 | Caption của bạn (tuỳ chọn) | Tiêu đề / Nhãn hiển thị UI |
| 5 | Check-in thành công! Bài viết đang chờ kiểm duyệt. | Thông báo / Toast / Trạng thái UI |
| 6 | Chơi ngay | Nút bấm / Nhãn thao tác UI |
| 7 | Chơi trực tiếp | Nút bấm / Nhãn thao tác UI |
| 8 | Chưa có dữ liệu xếp hạng. | Thông báo / Toast / Trạng thái UI |
| 9 | Chưa có khoảnh khắc nào phù hợp với bộ lọc hiện tại. | Thông báo / Toast / Trạng thái UI |
| 10 | Chọn ảnh từ thiết bị | Nút bấm / Nhãn thao tác UI |
| 11 | Chụp ảnh cùng địa điểm | Nút bấm / Nhãn thao tác UI |
| 12 | Các bước thực hiện Checkin | Tiêu đề / Nhãn hiển thị UI |
| 13 | Các khoảnh khắc nổi bật | Tiêu đề / Nhãn hiển thị UI |
| 14 | Cập nhật bảng xếp hạng mới nhất từ các thành viên trên Deep Culture | Đoạn mô tả nội dung / di sản |
| 15 | Giải trí | Tiêu đề / Nhãn hiển thị UI |
| 16 | Hòa mình vào không khí Tết cổ truyền ấm cúng bên mái nhà xưa, cùng những chú mèo đáng yêu chuẩn bị đón xuân và khám phá nét đẹp ngày Tết Việt. | Đoạn mô tả nội dung / di sản |
| 17 | Hạng cá nhân của bạn: | Tiêu đề / Nhãn hiển thị UI |
| 18 | Học tiếng Việt cùng Tiếng Việt TV | Tiêu đề / Nhãn hiển thị UI |
| 19 | Hỗ trợ: JPG, PNG (tối đa 10MB) | Tiêu đề / Nhãn hiển thị UI |
| 20 | Khoảnh khắc của bạn đã được ghi nhận và đang chờ kiểm duyệt để hiển thị trên không gian cộng đồng Deep Culture. | Đoạn mô tả nội dung / di sản |
| 21 | Khám phá Tiếng Việt TV | Tiêu đề / Nhãn hiển thị UI |
| 22 | Khám phá Tết cổ truyền và sắc màu 54 dân tộc Việt Nam qua các trò chơi tương tác, chơi trực tiếp ngay trên Deep Culture. | Đoạn mô tả nội dung / di sản |
| 23 | Khám phá trang phục & văn hóa 54 dân tộc Việt Nam | Tiêu đề / Nhãn hiển thị UI |
| 24 | Khám phá trang phục truyền thống và văn hóa đặc sắc của 54 dân tộc Việt Nam, làm nhiệm vụ tương tác và sưu tầm ảnh thật tại các điểm đến di sản. | Đoạn mô tả nội dung / di sản |
| 25 | Không thể gửi check-in lúc này. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 26 | Không thể tải danh sách khoảnh khắc. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 27 | Không tìm thấy địa điểm phù hợp. | Thông báo / Toast / Trạng thái UI |
| 28 | Kéo thả ảnh vào đây | Nút bấm / Nhãn thao tác UI |
| 29 | Ký ức Việt | Tiêu đề / Nhãn hiển thị UI |
| 30 | Mẹo nhỏ: Hãy đảm bảo ảnh rõ nét, có bạn và địa điểm để checkin được xác nhận nhanh chóng nhé! | Đoạn mô tả nội dung / di sản |
| 31 | Nhập caption cho ảnh checkin của bạn | Nút bấm / Nhãn thao tác UI |
| 32 | Những dấu chân khám phá được người dùng chia sẻ | Nút bấm / Nhãn thao tác UI |
| 33 | Nên xoay ngang trên điện thoại để có trải nghiệm tốt nhất | Tiêu đề / Nhãn hiển thị UI |
| 34 | Sum vầy | Tiêu đề / Nhãn hiển thị UI |
| 35 | Sắc Việt · Hành trình 54 dân tộc | Tiêu đề / Nhãn hiển thị UI |
| 36 | Thay đổi ảnh | Nút bấm / Nhãn thao tác UI |
| 37 | Tiếng Việt TV (mở trong thẻ mới) | Tiêu đề / Nhãn hiển thị UI |
| 38 | Trang phục | Tiêu đề / Nhãn hiển thị UI |
| 39 | Trò chơi văn hóa Việt | Nút bấm / Nhãn thao tác UI |
| 40 | Trải nghiệm tương tác | Tiêu đề / Nhãn hiển thị UI |
| 41 | Trở về mái nhà thân thương của bà những ngày giáp Tết, tận hưởng không khí sum họp ấm áp bên nồi bánh chưng và những ký ức xuân bình dị. | Đoạn mô tả nội dung / di sản |
| 42 | Tìm và chọn địa điểm bạn muốn check-in | Nút bấm / Nhãn thao tác UI |
| 43 | Tìm địa điểm cần check-in | Nút bấm / Nhãn thao tác UI |
| 44 | Tìm địa điểm cần check-in (tuỳ chọn) | Nút bấm / Nhãn thao tác UI |
| 45 | Tải lại | Nút bấm / Nhãn thao tác UI |
| 46 | Tải ảnh checkin của bạn | Nút bấm / Nhãn thao tác UI |
| 47 | Tải ứng dụng | Nút bấm / Nhãn thao tác UI |
| 48 | Tết Nhà Bà | Tiêu đề / Nhãn hiển thị UI |
| 49 | Tết Nhà Mèo | Tiêu đề / Nhãn hiển thị UI |
| 50 | Tết cổ truyền | Tiêu đề / Nhãn hiển thị UI |
| 51 | Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt. | Đoạn mô tả nội dung / di sản |
| 52 | Xem khoảnh khắc | Nút bấm / Nhãn thao tác UI |
| 53 | Xem trước ảnh | Nút bấm / Nhãn thao tác UI |
| 54 | Xem trước ảnh check-in | Nút bấm / Nhãn thao tác UI |
| 55 | Xóa bộ lọc | Nút bấm / Nhãn thao tác UI |
| 56 | Xóa địa điểm đã chọn | Nút bấm / Nhãn thao tác UI |
| 57 | Xếp | Tiêu đề / Nhãn hiển thị UI |
| 58 | hạng | Tiêu đề / Nhãn hiển thị UI |
| 59 | Đang chơi trò chơi | Nút bấm / Nhãn thao tác UI |
| 60 | Đang lưu check-in... | Tiêu đề / Nhãn hiển thị UI |
| 61 | Đang tìm kiếm... | Nút bấm / Nhãn thao tác UI |
| 62 | Đang tải trò chơi... | Thông báo / Toast / Trạng thái UI |
| 63 | Đang tải ảnh lên... | Thông báo / Toast / Trạng thái UI |
| 64 | Đang xử lý... | Thông báo / Toast / Trạng thái UI |
| 65 | Đón xuân rộn ràng cùng gia đình mèo Việt | Tiêu đề / Nhãn hiển thị UI |
| 66 | điểm di sản | Tiêu đề / Nhãn hiển thị UI |
| 67 | Ảnh check-in di sản | Tiêu đề / Nhãn hiển thị UI |
| 68 | Ảnh check-in sẽ hiển thị ở đây | Tiêu đề / Nhãn hiển thị UI |

### Route `/dong-chay-thoi-gian` — `63` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | - Dòng chảy thời gian \| Deep Culture | Tiêu đề / Nhãn hiển thị UI |
| 2 | - xưa và nay | Tiêu đề / Nhãn hiển thị UI |
| 3 | Biểu tượng Thủ đô Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 4 | Biểu tượng giao thương đa văn hóa Việt - Nhật - Hoa tại thương cảng Hội An suốt hơn 400 năm lịch sử. | Đoạn mô tả nội dung / di sản |
| 5 | Bê tông cốt thép, rèm hoa đá cách điệu đốt trúc | Tiêu đề / Nhãn hiển thị UI |
| 6 | Bảo tồn nguyên vẹn, di sản UNESCO | Tiêu đề / Nhãn hiển thị UI |
| 7 | Chiều dài 18m bắc qua lạch nước Hoài Giang | Tiêu đề / Nhãn hiển thị UI |
| 8 | Chiều dài hơn 2.290m bắc qua sông Hồng | Tiêu đề / Nhãn hiển thị UI |
| 9 | Chiều dài mặt chính ~58m, lầu Ngũ Phụng hai tầng | Tiêu đề / Nhãn hiển thị UI |
| 10 | Chùa Cầu | Tiêu đề / Nhãn hiển thị UI |
| 11 | Cuối thế kỷ XIX (1877-1880) | Tiêu đề / Nhãn hiển thị UI |
| 12 | Cây cầu thép đầu tiên bắc qua sông Hồng, chứng nhân lịch sử hào hùng của Thủ đô Hà Nội qua ba thế kỷ. | Đoạn mô tả nội dung / di sản |
| 13 | Công trình kiến trúc Roman kết hợp Gothic tiêu biểu giữa trung tâm Sài Gòn với mặt đứng gạch đỏ Marseille không tô trát. | Đoạn mô tả nội dung / di sản |
| 14 | Cầu Long Biên - Hà Nội | Tiêu đề / Nhãn hiển thị UI |
| 15 | Cổng chính phía Nam của Hoàng thành Huế, nơi diễn ra những nghi lễ trọng đại nhất của vương triều Nguyễn. | Đoạn mô tả nội dung / di sản |
| 16 | Cụm hai ngọn tháp Chăm Pa cổ kính mang dấu ấn giao thoa kiến trúc Chăm - Khmer tại Quy Nhơn. | Đoạn mô tả nội dung / di sản |
| 17 | Di sản lịch sử đang khai thác và bảo tồn | Tiêu đề / Nhãn hiển thị UI |
| 18 | Di tích quốc gia đặc biệt | Tiêu đề / Nhãn hiển thị UI |
| 19 | Dinh Độc Lập | Tiêu đề / Nhãn hiển thị UI |
| 20 | Diện tích xây dựng 4.500 m², cao 26m | Tiêu đề / Nhãn hiển thị UI |
| 21 | Dài 93m, rộng 35m, hai tháp chuông cao 57,6m | Tiêu đề / Nhãn hiển thị UI |
| 22 | Gia Lai (Quy Nhơn) | Tiêu đề / Nhãn hiển thị UI |
| 23 | Gác Khuê Văn tựa ngôi sao Khuê tỏa sáng đạo học trong quần thể Văn Miếu - Quốc Tử Giám. | Đoạn mô tả nội dung / di sản |
| 24 | Gạch nung Chăm Pa, đá sa thạch | Tiêu đề / Nhãn hiển thị UI |
| 25 | Gạch nung, gỗ lim, đá xanh chạm khắc | Tiêu đề / Nhãn hiển thị UI |
| 26 | Gạch trần Marseille, đá xanh Biên Hòa, kính màu | Tiêu đề / Nhãn hiển thị UI |
| 27 | Gồm tám mái hai tầng, vuông vắn kiểu chồng diêm | Tiêu đề / Nhãn hiển thị UI |
| 28 | Gỗ lim, trụ đá, mái ngói âm dương | Tiêu đề / Nhãn hiển thị UI |
| 29 | Gỗ sơn son thếp vàng, gạch Bát Tràng | Tiêu đề / Nhãn hiển thị UI |
| 30 | Khuê Văn Các | Tiêu đề / Nhãn hiển thị UI |
| 31 | Khánh thành năm 1902 | Tiêu đề / Nhãn hiển thị UI |
| 32 | Không thể tải tư liệu dòng chảy thời gian của di sản này. | Thông báo / Toast / Trạng thái UI |
| 33 | Kiến trúc Hiện đại Việt Nam, 1962-1966 | Tiêu đề / Nhãn hiển thị UI |
| 34 | Kết cấu thép dầm công-xôn, trụ đá xây | Tiêu đề / Nhãn hiển thị UI |
| 35 | Ngọ Môn | Tiêu đề / Nhãn hiển thị UI |
| 36 | Nhà thờ Đức Bà Sài Gòn | Tiêu đề / Nhãn hiển thị UI |
| 37 | Quần thể rộng hơn 54.000 m² | Tiêu đề / Nhãn hiển thị UI |
| 38 | Thanh đối chiếu ảnh xưa và nay của | Tiêu đề / Nhãn hiển thị UI |
| 39 | Thiết kế bởi kiến trúc sư Ngô Viết Thụ, kết hợp hài hòa giữa triết lý phương Đông cổ điển và ngôn ngữ kiến trúc hiện đại. | Đoạn mô tả nội dung / di sản |
| 40 | Tháp Bắc cao khoảng 20m, Tháp Nam cao khoảng 18m | Tiêu đề / Nhãn hiển thị UI |
| 41 | Tháp Đôi | Tiêu đề / Nhãn hiển thị UI |
| 42 | Triều Lý, năm 1070 | Tiêu đề / Nhãn hiển thị UI |
| 43 | Triều Nguyễn, năm 1805 | Tiêu đề / Nhãn hiển thị UI |
| 44 | Triều Nguyễn, năm 1833 | Tiêu đề / Nhãn hiển thị UI |
| 45 | Trường đại học đầu tiên của Việt Nam, lưu giữ 82 bia Tiến sĩ - Di sản tư liệu thế giới UNESCO. | Đoạn mô tả nội dung / di sản |
| 46 | Video dòng chảy thời gian - | Tiêu đề / Nhãn hiển thị UI |
| 47 | Vui lòng chọn di sản ở bộ lọc bên trái trước khi | Thông báo / Toast / Trạng thái UI |
| 48 | Văn Miếu - Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 49 | Văn Miếu Quốc Tử Giám | Tiêu đề / Nhãn hiển thị UI |
| 50 | Văn hóa Chăm Pa, Thế kỷ XII-XIII | Tiêu đề / Nhãn hiển thị UI |
| 51 | Vừa hoàn tất trùng tu tổng thể năm 2024 | Tiêu đề / Nhãn hiển thị UI |
| 52 | Xưa & Nay | Tiêu đề / Nhãn hiển thị UI |
| 53 | Đang tải ảnh đối chiếu " | Thông báo / Toast / Trạng thái UI |
| 54 | Đang được trùng tu bảo tồn nguyên bản | Tiêu đề / Nhãn hiển thị UI |
| 55 | Đà Nẵng (Phố cổ Hội An) | Tiêu đề / Nhãn hiển thị UI |
| 56 | Đá thanh, gạch vồ, gỗ lim và ngói lưu ly | Tiêu đề / Nhãn hiển thị UI |
| 57 | Đã bỏ lưu " | Thông báo / Toast / Trạng thái UI |
| 58 | Đã lưu tư liệu đối chiếu " | Thông báo / Toast / Trạng thái UI |
| 59 | Được bảo tồn và trùng tu một phần | Tiêu đề / Nhãn hiển thị UI |
| 60 | Đại Nội Huế | Tiêu đề / Nhãn hiển thị UI |
| 61 | Đầu thế kỷ XVII | Tiêu đề / Nhãn hiển thị UI |
| 62 | Đối chiếu toàn màn hình - | Tiêu đề / Nhãn hiển thị UI |
| 63 | Độ tin cậy AI: | Tiêu đề / Nhãn hiển thị UI |

### Route `/cong-dong/khoanh-khac` — `7` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | Chưa có khoảnh khắc nào phù hợp với bộ lọc hiện tại. | Thông báo / Toast / Trạng thái UI |
| 2 | Không thể tải danh sách khoảnh khắc. Vui lòng thử lại. | Thông báo / Toast / Trạng thái UI |
| 3 | Những dấu chân khám phá được người dùng chia sẻ | Nút bấm / Nhãn thao tác UI |
| 4 | Phân trang khoảnh khắc | Tiêu đề / Nhãn hiển thị UI |
| 5 | Trang trước | Tiêu đề / Nhãn hiển thị UI |
| 6 | Tất cả khoảnh khắc | Tiêu đề / Nhãn hiển thị UI |
| 7 | Xóa bộ lọc | Nút bấm / Nhãn thao tác UI |

### Route `/ke-chuyen/bai-viet/[slug]` — `2` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | Chia sẻ bài viết | Nút bấm / Nhãn thao tác UI |
| 2 | phút đọc | Tiêu đề / Nhãn hiển thị UI |

### Route `/chat` — `1` chuỗi
- **File JS Chunk**: `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js`

| # | Chuỗi tiếng Việt bị hardcode | Vị trí / Loại UI |
| :---: | :--- | :--- |
| 1 | Chưa có mô tả chi tiết. | Thông báo / Toast / Trạng thái UI |
