# Báo cáo Kiểm thử Ngôn ngữ: English (en)

## 1. Tổng quan

- **URL gốc kiểm thử**: `https://v3-deepculture.vercel.app/en` (so sánh với `https://v3-deepculture.vercel.app/vi`)
- **Từ điển i18n (`data/i18n/en.json`)**: `723/723` keys
- **Lỗi i18n JSON**: Critical: **0** | Major: **0** | Minor: **0**
- **Trang chức năng (`16` routes)**: **15/16** trang có vấn đề ngôn ngữ/metadata
- **Trang `/van-hoa/*` (`659` routes)**: Đã tải **659/659** (Redirect 307/308: **0**). Số trang lẫn tiếng Việt: **643** (trong đó `<title>` tiếng Việt: **250**)

## 2. Chi tiết Lỗi trên các Trang Chức năng (kèm URL & So sánh `vi` vs `en`)

### `/`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Deep Culture - Nền tảng Di sản Văn hóa Việt Nam`
  - `en`: `Deep Culture - Vietnamese Cultural Heritage Platform` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá chiều sâu văn hóa Việt Nam qua bản đồ văn hóa số, dòng chảy thời gian và kho tri thức di sản các vùng miền.`
  - `en`: `Discover Vietnamese culture in depth through our digital cultural map, flow of time, and regional heritage knowledge.` 
- **Text tiếng Việt bị sót trên trang `en` (41 đoạn)**:
  - `Nhà thờ Lòng Sông`
  - `Tháp Đôi (Tháp Hưng Thạnh)`
  - `Cầu Trường Tiền (cầu Tràng Tiền)`
  - `Chùa Thiên Mụ (chùa Linh Mụ)`
  - `Cửa Hiển Nhơn`
  - `Côn Sơn Pagoda`
  - `Phước Lộc Pagoda`
  - `Hải Lâm Pagoda`
  - `Sùng Nghiêm Pagoda`
  - `Tu viện Khánh An - Dấu ấn kiến trúc gỗ cổ truyền và tháp chuông thanh tịnh`
  - `Ngã ba Đồng Lộc - Tọa độ lửa bất tử trên tuyến đường Trường Sơn lịch sử`
  - `Tháp Tường Long - Ngọn bảo tháp nghìn năm trên đỉnh núi Long Sơn Đồ Sơn`
  - `Nhà thờ Mằng Lăng - Thánh đường Gothic cổ kính lưu giữ sách chữ Quốc ngữ đầu tiên`
  - `Chùa Minh Đức - Công trình tâm linh kỳ vĩ với đại tượng Quan Âm trên đỉnh Thiên Mã`
  - `Suối Vàng - Thác Tình Yêu: Vẻ đẹp huyền thoại giữa Vườn quốc gia Hoàng Liên`
  - `Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết`
  - `Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách`
  - `Tết Việt 2027`
  - `TẾT NGUYÊN ĐÁN`
  - `Nhộn nhịp phố Tết: Người dân tấp nập sắm hoa, sắm Tết.`
  - _...và 21 đoạn khác_

### `/cong-dong`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/cong-dong
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/cong-dong
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Cộng đồng \| Deep Culture`
  - `en`: `Community \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Không gian kết nối chuyên gia, nhà nghiên cứu và cộng đồng yêu văn hóa Việt.`
  - `en`: `A space connecting experts, researchers, and enthusiasts of Vietnamese cultural heritage.` 
- **Text tiếng Việt bị sót trên trang `en` (44 đoạn)**:
  - `Các khoảnh khắc nổi bật`
  - `Những dấu chân khám phá được người dùng chia sẻ`
  - `Tỉnh / Thành phố`
  - `Tất cả`
  - `Địa điểm`
  - `Chủ đề văn hoá`
  - `Sắp xếp theo`
  - `Phổ biến`
  - `Xem thêm`
  - `Bảng xếp hạng Deep Culture`
  - `Cập nhật bảng xếp hạng mới nhất từ các thành viên trên Deep Culture`
  - `ĐỊA ĐIỂM CHECKIN NHIỀU NHẤT`
  - `Hạng cá nhân của bạn:`
  - `Xếp`
  - `hạng`
  - `Tên địa điểm`
  - `Lượt checkin`
  - `Tên tỉnh thành`
  - `Người dùng`
  - `Điểm số sao`
  - _...và 24 đoạn khác_

### `/cong-dong/khoanh-khac`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/cong-dong/khoanh-khac
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/cong-dong/khoanh-khac
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture`
  - `en`: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá toàn bộ khoảnh khắc check-in văn hóa và di sản được cộng đồng Deep Culture chia sẻ trên khắp Việt Nam.`
  - `en`: `Khám phá toàn bộ khoảnh khắc check-in văn hóa và di sản được cộng đồng Deep Culture chia sẻ trên khắp Việt Nam.` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (2 đoạn)**:
  - `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture`
  - `Đang tải khoảnh khắc...`

### `/dong-chay-thoi-gian`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/dong-chay-thoi-gian
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/dong-chay-thoi-gian
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Dòng chảy thời gian - Di sản xưa và nay \| Deep Culture`
  - `en`: `Flow of Time - Heritage Then & Now \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Ứng dụng công nghệ tái hiện, đối chiếu ảnh tư liệu xưa và diện mạo hôm nay của các di sản văn hóa Việt Nam qua dòng chảy thời gian.`
  - `en`: `Using technology to visualize and compare historical archival photos with present-day views of Vietnamese cultural heritage across the flow of time.` 
- **Text tiếng Việt bị sót trên trang `en` (8 đoạn)**:
  - `Nhà thờ Lòng Sông`
  - `Tháp Đôi (Tháp Hưng Thạnh)`
  - `Cầu Trường Tiền (cầu Tràng Tiền)`
  - `Chùa Thiên Mụ (chùa Linh Mụ)`
  - `Cửa Hiển Nhơn`
  - `Đại Nội Huế`
  - `Phu Văn Lâu`
  - `Cầu Long Biên`

### `/hoc-tieng-viet`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/hoc-tieng-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/hoc-tieng-viet
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Học tiếng Việt \| Deep Culture`
  - `en`: `Learn Vietnamese \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Học tiếng Việt cùng Tiếng Việt TV: luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt.`
  - `en`: `Learn Vietnamese with Tieng Viet TV: practice pronunciation and converse with AI through everyday Vietnamese life scenarios.` 
- **Text tiếng Việt bị sót trên trang `en` (7 đoạn)**:
  - `Cộng đồng Deep Culture`
  - `Học tiếng Việt cùng Tiếng Việt TV`
  - `Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt.`
  - `Khám phá Tiếng Việt TV`
  - `(mở trong thẻ mới)`
  - `Tải ứng dụng`
  - `Tiếng Việt TV (mở trong thẻ mới)`

### `/ke-chuyen`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Kể chuyện văn hóa \| Deep Culture`
  - `en`: `Cultural Storytelling \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá các bài viết, video và infographic kể chuyện chiều sâu văn hóa số và di sản Việt Nam.`
  - `en`: `Discover articles, videos, and infographics exploring digital culture and Vietnamese heritage.` 
- **Text tiếng Việt bị sót trên trang `en` (15 đoạn)**:
  - `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời`
  - `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
  - `Quan niệm về “An cư lạc nghiệp”`
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
  - `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`
  - `Phong tục cưới hỏi của người Việt`
  - `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt`
  - `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `Tu viện Khánh An - Dấu ấn kiến trúc gỗ cổ truyền và tháp chuông thanh tịnh`
  - `Ngã ba Đồng Lộc - Tọa độ lửa bất tử trên tuyến đường Trường Sơn lịch sử`
  - `Tháp Tường Long - Ngọn bảo tháp nghìn năm trên đỉnh núi Long Sơn Đồ Sơn`
  - `Nhà thờ Mằng Lăng - Thánh đường Gothic cổ kính lưu giữ sách chữ Quốc ngữ đầu tiên`
  - `Chùa Minh Đức - Công trình tâm linh kỳ vĩ với đại tượng Quan Âm trên đỉnh Thiên Mã`
  - `Suối Vàng - Thác Tình Yêu: Vẻ đẹp huyền thoại giữa Vườn quốc gia Hoàng Liên`

### `/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture`
  - `en`: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (17 đoạn)**:
  - `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture`
  - `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt`
  - `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `Từ đêm giao thừa đến rằm tháng Giêng, nhiều người Việt vẫn có thói quen đến đền, chùa, dâng nén hương cầu bình an cho gia đình. Gắn với Phật…`
  - `Khởi đầu của một năm và của sự sống`
  - `Với người Việt, Tết là dịp tiễn năm cũ, đón năm mới và đó cũng là thời điểm dành cho những sinh hoạt tín ngưỡng quen thuộc của các gia đình.…`
  - `[Ảnh 2] Quan niệm dân gian phương Đông có câu “Xuân sinh, Hạ trưởng, Thu liễm, Đông tàng”, nói về nhịp tuần hoàn của tự nhiên: xuân vạn vật …`
  - `Nghi lễ và những nếp quen trong hành trình đi lễ đầu năm`
  - `Ngay từ đêm giao thừa, nhiều người đã ra khỏi nhà để đến đền, chùa. Giữa thời khắc chuyển giao của năm cũ và năm mới, chuyến đi lễ mang ý ng…`
  - `[Ảnh 3] Đêm giao thừa, nhiều gia đình ghé ngôi đền, chùa gần nhà. Sang những ngày Tết, có người đi xa hơn, tìm về những nơi thờ tự nổi tiếng…`
  - `Giữ nét đẹp đi lễ đầu năm trong đời sống hôm nay`
  - `[Ảnh 4] Trong những ngày đầu năm, thường gặp nhiều người trẻ đến chùa cùng gia đình hoặc bạn bè. Ngoài những mong ước về học tập và công việ…`
  - `[Ảnh 5] Giữ nếp đi lễ cũng là giữ gìn sự trang nghiêm nơi thờ tự. Người đi chùa có thể dâng hoa, thắp hương theo hướng dẫn, không đặt tiền l…`
  - `Sau một năm nhiều lo toan, người Việt ta dù ở bất cứ nơi đầu, vẫn luôn giữ chọn niềm tin, gửi vào nén hương đầu xuân những mong ước bình dị:…`
  - `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
  - `Quan niệm về “An cư lạc nghiệp”`
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`

### `/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture`
  - `en`: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (27 đoạn)**:
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture`
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
  - `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `Mâm cơm gia đình miền Bắc. Ảnh: Internet`
  - `Có những hương vị cứ nhắc đến là người ta nhớ ngay một mùa: bát canh cua rau đay trong ngày hè oi ả, gói cốm thơm khi thu về hay nồi canh ch…`
  - `Khi mở gói cốm bọc lá sen, hương thơm của nếp non dễ gợi nhớ đến mùa thu Hà Nội. Cốm chẳng cần chế biến cầu kỳ. Người ta nhấm nháp vài hạt c…`
  - `Ở miền Tây, người ta lại đón mùa bằng những con nước. Khi nước từ thượng nguồn Mê Kông đổ về đồng bằng, cá linh theo dòng nước, bông điên đi…`
  - `“Mùa nào thức nấy”: Kinh nghiệm từ ruộng đồng tới gian bếp`
  - `Với những người sống gắn bó với ruộng đồng, vườn tược và sông nước, chuyện hôm nay ăn gì vốn phụ thuộc nhiều vào mùa vụ. Bữa cơm vì thế thay…`
  - `Chẳng phải ai cũng nhớ lịch mùa vụ, nhưng qua những lần đi chợ, làm ruộng, nấu cơm, người ta dần biết khi nào có măng non, lúc nào lúa nếp v…`
  - `Ăn theo mùa còn là biết lựa cách nấu cho hợp với tiết trời. Trưa hè oi ả ở miền Bắc, chỉ một bát canh cua rau đay ăn cùng cà pháo muối giòn …`
  - `Chẳng cần đến sách ghi công thức, bà và mẹ thường biết mùa nào nên nấu món gì, nguyên liệu nào khi ăn cùng nhau sẽ hợp vị. Đó là kinh nghiệm…`
  - `Đi dọc đất nước, mỗi miền một vị mùa`
  - `Cùng một câu nói “mùa nào thức nấy”, nhưng ở mỗi miền đất nước, người ta có hình dung riêng về thức ăn theo mùa. Nơi có bốn mùa rõ rệt, nơi …`
  - `[Series ảnh mâm cơm các miền]`
  - `Ở miền Bắc, sự chuyển mùa hiện rõ trong những món ăn quen thuộc. Xuân có măng non, hè có canh cua rau đay và cà pháo. Chớm thu, người ta mon…`
  - `Miền Trung có những tháng nắng gắt và những đợt mưa bão kéo dài. Người dân ở nhiều địa phương đã quen tận dụng sản vật sẵn có và dành dụm th…`
  - `Xuôi về đồng bằng sông Cửu Long vào mùa nước nổi, người ta có thể gặp nồi canh chua cá linh nấu với bông điên điển ở Đồng Tháp. Người nấu th…`
  - `Giữ hương vị quê nhà trong nhịp sống hiện đại`
  - `Trong cuộc sống hiện đại ngày nay, người ta có thể dễ dàng mua được nhiều loại rau quả ngay cả vào những tháng trước kia khó tìm. Việc vận c…`
  - _...và 7 đoạn khác_

### `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Phong tục cưới hỏi của người Việt \| Deep Culture`
  - `en`: `Phong tục cưới hỏi của người Việt \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (36 đoạn)**:
  - `Phong tục cưới hỏi của người Việt \| Deep Culture`
  - `Phong tục cưới hỏi của người Việt`
  - `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `Đám cưới của những gia đình trung lưu tại miền Bắc trong thời Pháp thuộc. Ảnh: Internet`
  - `Phong tục cưới hỏi của người Việt được hình thành và lưu truyền qua nhiều thế hệ, gắn với những quan niệm về hôn nhân, gia đình và tình thân…`
  - `Một mâm trầu cau nhà trai mang sang nhà gái mở đầu câu chuyện cưới xin ở nhiều gia đình Việt. Từ lúc đặt lễ vật xuống, hai bên chính thức th…`
  - `Xưa kia, chuyện kết hôn gắn liền với trách nhiệm của của người làm con đến hai bên gia đình, họ hàng, bạn bè gần xa, bà con lối xóm. Các ngh…`
  - `Hôn nhân trong quan niệm truyền thống của người Việt`
  - `Trong xã hội truyền thống, việc dựng vợ gả chồng được xem là chuyện quan trọng trong cuộc đời của mỗi người. Bên cạnh tương lai của đôi trẻ,…`
  - `[Ảnh 2] Quan niệm ấy hiện rõ trong những cuộc gặp trước ngày cưới. Nhà trai mang lễ sang thưa chuyện và ngỏ lời kết duyên cho con; nhà gái đ…`
  - `Nhìn lại những cuộc hôn nhân thuở trước cho thấy quyền lựa chọn của đôi trẻ không phải lúc nào cũng được coi trọng. Trong vài hoàn cảnh, quy…`
  - `Những nghi lễ trong phong tục cưới hỏi`
  - `Tùy từng gia đình và địa phương, việc cưới xin có thể khác nhau về tên gọi, trình tự và mức độ trang trọng. Dù vậy, nhiều nghi lễ quen thuộc…`
  - `Lễ dạm ngõ`
  - `là dịp hai gia đình gặp mặt chính thức lần đầu để bàn chuyện cưới xin. Nhà trai đến nhà gái, thưa chuyện về tình cảm của đôi trẻ và ngỏ ý ch…`
  - `Lễ ăn hỏi`
  - `là dịp hai bên chính thức xác nhận việc cưới xin. Nhà trai sửa soạn lễ vật mang sang nhà gái, đại diện hai gia đình thưa chuyện, trao nhận l…`
  - `Lễ cưới và đón dâu`
  - `là dịp đôi trẻ ra mắt họ hàng, bạn bè trong ngày thành hôn. Tùy nếp từng nhà, đôi vợ chồng có thể thắp hương trước ban thờ gia tiên, nghe ch…`
  - `Lễ lại mặt`
  - _...và 16 đoạn khác_

### `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture`
  - `en`: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (24 đoạn)**:
  - `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture`
  - `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam`
  - `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `Từ những xấp tiền giấy, bộ quần áo đến các vật dụng được làm bằng giấy, phong tục đốt vàng mã từ lâu đã hiện diện trong đời sống tín ngưỡng …`
  - `Vào ngày giỗ chạp, dịp lễ Tết, bên cạnh mâm cơm, hoa quả và nén hương, các gia đình Việt Nam vẫn luôn chu toàn chuẩn bị, sắm sửa vàng mã dân…`
  - `Không riêng trong những ngày cúng giỗ tại nhà, vàng mã còn xuất hiện ở nhiều không gian thờ tự của cộng đồng như đền, phủ, điện thờ và một s…`
  - `Niềm tin về sự tiếp nối`
  - `Trong quan niệm dân gian của nhiều người Việt, sự gắn bó giữa người sống và người đã khuất vẫn được duy trì sau khi một người qua đời. Vào n…`
  - `[Ảnh 2] Khi nghĩ đến người thân ở một thế giới khác, có người cho rằng họ cũng cần quần áo, tiền bạc và những vật dụng thường ngày. Vàng mã …`
  - `Mỗi gia đình, vùng miền hay cộng đồng tín ngưỡng có thể có những quan niệm riêng về thế giới sau cái chết. Không phải ai giữ tục đốt vàng mã…`
  - `Vàng mã trong đời sống thờ cúng của người Việt`
  - `Trong mỗi gia đình, vàng mã thường được chuẩn bị vào những dịp con cháu tưởng nhớ tới ông bà, tổ tiên, người thân. Từ việc chọn từng món đồ …`
  - `Ở các đền, phủ và điện thờ, vàng mã lại gắn với những thực hành tín ngưỡng có ý nghĩa khác. Người đi lễ có thể chuẩn bị vàng mã cùng các lễ …`
  - `Ở một số ngôi chùa, việc người dân mang vàng mã tới dâng hoặc hóa vàng cần được nhìn nhận trong bối cảnh giao thoa với tín ngưỡng dân gian; …`
  - `Cùng là việc dâng vàng mã, nhưng ở mỗi không gian thờ tự, người dân có thể gửi gắm những tình cảm, mong cầu khác nhau. Trong gia đình, lễ vậ…`
  - `Những vật phẩm giấy và sự biến đổi của tập tục`
  - `Nhìn vào một cửa hàng vàng mã, người ta có thể thấy nhiều món đồ bằng giấy mô phỏng những vật dụng trong đời sống. Ngoài tiền giấy, quần áo …`
  - `Từng món đồ bằng giấy phần nào lưu lại dấu ấn của thời đại. Khi vật dụng sinh hoạt trong các gia đình thay đổi, hình thức những món vàng mã …`
  - `Dù những món lễ vật đã có nhiều đổi thay về hình thức, mong muốn tưởng nhớ người thân vẫn là một trong những lý do khiến tập tục được tiếp n…`
  - `Khi tìm hiểu tục đốt vàng mã, điều đáng quan tâm không chỉ là người ta chuẩn bị bao nhiêu lễ vật, hay những món đồ ấy có hình dáng thế nào. …`
  - _...và 4 đoạn khác_

### `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture`
  - `en`: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (24 đoạn)**:
  - `Quan niệm về “An cư lạc nghiệp” \| Deep Culture`
  - `Quan niệm về “An cư lạc nghiệp”`
  - `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `Các thành viên trong gia đình cùng nhau gói bánh chưng. Ảnh: Internet`
  - `“An cư lạc nghiệp” từ lâu là câu nói quen thuộc trong đời sống người Việt. Nhà không chỉ nơi để ta về nghỉ ngơi sau một ngày làm việc vất vả…`
  - `Trong những lần bàn chuyện lập gia đình, câu hỏi “Đã có nhà chưa?” đôi khi được nhắc tới cùng chuyện công việc hay dự định tương lai. Với nh…`
  - `Quan niệm “an cư lạc nghiệp” vẫn gợi nhắc con người về mong muốn có nơi ở yên ổn để làm ăn, chăm lo gia đình và tính chuyện lâu dài. Với ngư…`
  - `Một mái nhà có ý nghĩa gì ngoài chuyện che mưa nắng?`
  - `Ở nhiều làng quê trước đây, ngôi nhà thường nằm trong một khuôn viên gồm sân, vườn, ao, chuồng trại hoặc mảnh ruộng gần nhà. Công việc làm ă…`
  - `Trong không gian ấy, nhà cửa gắn với đất đai và sinh kế. Một gia đình có nơi ở ổn định cũng có điều kiện duy trì việc canh tác, chăn nuôi, l…`
  - `Nhưng điều khiến một mái nhà trở nên quan trọng không chỉ nằm ở khả năng bảo đảm cuộc sống vật chất. Đó còn là nơi duy trì những nếp sinh ho…`
  - `Khi người ta phải chọn giữa một mái nhà và cơ hội làm ăn`
  - `Theo cách hiểu quen thuộc, an cư thường đi trước lạc nghiệp. Người ta mong có nhà cửa, chỗ ở ổn định để yên tâm làm việc, nuôi dạy con cái v…`
  - `[Ảnh 3] Tuy nhiên, không phải người nào cũng có điều kiện ổn định chỗ ở trước khi tìm được công việc phù hợp. Với nhiều người rời quê lên th…`
  - `“An cư” và “lạc nghiệp” vì vậy có mối quan hệ qua lại, chứ không nhất thiết phải diễn ra theo một thứ tự cố định. Công việc và thu nhập giúp…`
  - `Ước mong của cha mẹ và lựa chọn của con cái`
  - `Ở nhiều gia đình, việc dựng nhà còn gắn với tình cảm mà cha mẹ và con cái dành cho nhau. Cha mẹ dành dụm xây nhà, mong con cái có chỗ ở khi …`
  - `Mái nhà vì thế mang theo những kỳ vọng của cả hai thế hệ. Với cha mẹ, đó có thể là thành quả sau nhiều năm làm lụng và cũng là tài sản muốn …`
  - `Một số người trẻ hôm nay muốn có công việc vững vàng, trải nghiệm cuộc sống và dành dụm trước khi mua nhà hoặc lập gia đình. Họ có thể thuê …`
  - `Sự khác biệt ấy không có nghĩa thế hệ này coi trọng gia đình hơn thế hệ kia. Điều kiện kinh tế, giá nhà, môi trường việc làm và cách thu xếp…`
  - _...và 4 đoạn khác_

### `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture`
  - `en`: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (21 đoạn)**:
  - `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture`
  - `Từ mái đình đến tình làng ở miền quê Bắc Bộ`
  - `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `Cổng làng Mông Phụ, Đường Lâm (Hà Nội). Ảnh: Internet`
  - `Từ mái đình, giếng nước đến tình làng nghĩa xóm, người dân Bắc Bộ đã cùng nhau vun đắp nếp sống quê hương trong mỗi xóm làng qua nhiều thế h…`
  - `Về nhiều làng quê đồng bằng Bắc Bộ, người ta vẫn bắt gặp những con đường lát gạch quanh co, mái đình đã phủ rêu hay chiếc giếng nằm bên lối …`
  - `Đình làng, hương ước và những thiết chế định hình đời sống chung`
  - `Trong nhiều làng truyền thống ở đồng bằng Bắc Bộ, đình làng nằm ở vị trí trang trọng và gắn bó với đời sống chung. Đây thường là nơi thờ Thà…`
  - `Để nhiều gia đình có thể chung sống và cùng lo việc làng, người dân xưa đã đề ra những quy ước riêng. Hương ước là một hình thức tự quản tru…`
  - `Câu nói dân gian “Phép vua thua lệ làng” phần nào gợi ra sức ảnh hưởng của lệ làng trong xã hội xưa. Khi ấy, vị thế của mỗi người còn chịu s…`
  - `Tình làng nghĩa xóm trong đời sống người dân Bắc Bộ`
  - `Nếu đình làng và hương ước góp phần định hình nền nếp chung thì tình nghĩa xóm giềng lại được vun đắp qua cách người dân đối đãi với nhau mỗ…`
  - `Những ngày vào vụ, nhà này sang giúp nhà kia cho kịp công việc. Nghe tin có người đau ốm, bà con lối xóm lại ghé hỏi thăm; nhà có đám cưới, …`
  - `Tình cảm ấy càng rõ trong những ngày hội làng. Người lớn sửa soạn lễ rước, tế lễ hay chuẩn bị các trò diễn dân gian; trẻ nhỏ háo hức theo ch…`
  - `Nếp sống làng quê trước những chuyển động của thời đại`
  - `Nhịp sống làng quê thuở trước thường theo mùa vụ. Khi công việc ngoài đồng tạm vơi bớt, người ta lại có thời gian thăm nom họ hàng, lo những…`
  - `Cùng với quá trình công nghiệp hóa và đô thị hóa, làng quê nay đã có nhiều đổi thay. Ở không ít nơi, ruộng đồng dần thu hẹp, nhà cao tầng và…`
  - `Một ngày trở về, có thể con đường làng đã rộng hơn, mái nhà xưa cũng không còn. Nhưng khi gặp lại người hàng xóm cũ, nghe tiếng gọi thân que…`
  - `Quan niệm về “An cư lạc nghiệp”`
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời`
  - _...và 1 đoạn khác_

### `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture`
  - `en`: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `en`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `en` (43 đoạn)**:
  - `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture`
  - `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời`
  - `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `Ruộng bậc thang Mù Cang Chải (Yên Bái). Ảnh: Internet`
  - `Đất và nước nuôi lớn những mùa màng`
  - `Trong ký ức của nhiều người Việt, quê nhà là cánh đồng trải rộng, con đường nhỏ dẫn về làng và gian bếp thoảng mùi cơm mới. Đằng sau những h…`
  - `Phù sa bồi ruộng, con người dựng làng`
  - `[Ảnh 2] Khí hậu nhiệt đới gió mùa, nguồn nước và đất phù sa là điều kiện thuận lợi để nghề trồng lúa phát triển ở Việt Nam. Từ lưu vực sông …`
  - `Đất đai dù màu mỡ vẫn cần bàn tay con người khai phá. Muốn làm nên một thửa ruộng, người nông dân phải biết nhìn thế đất, hiểu dòng nước, gi…`
  - `Qua bao năm gắn bó với đồng ruộng, tình cảm của con người dành cho mảnh đất mình sinh sống cũng dần sâu đậm. Vùng đất từng nuôi sống gia đìn…`
  - `Hạt lúa giữ bước chân người`
  - `[Ảnh 3] Nghề nông ở mỗi vùng phát triển theo những điều kiện riêng, với nhiều phương thức canh tác khác nhau. Những dấu tích thóc gạo, vỏ tr…`
  - `Khi đã cải tạo được ruộng đất và biết dự trữ lương thực, con người có thêm điều kiện an cư lâu dài. Từng thửa ruộng được chăm chút từ đời ch…`
  - `Chung một dòng nước, bền một tình làng`
  - `Việc đồng cần những bàn tay chung`
  - `Người trồng lúa nước luôn phải tính đến thời vụ. Sau khi làm đất là gieo mạ, cấy lúa, rồi đưa nước vào, tháo nước đúng lúc. Công việc mùa vụ…`
  - `Nguồn nước tưới thường đi qua nhiều thửa ruộng. Một đoạn mương bị tắc có thể khiến ruộng phía dưới thiếu nước, một bờ vùng bị vỡ có thể ảnh …`
  - `Từ những công việc cần nhiều người chung sức, cư dân dần quen với việc cùng nhau bàn bạc, phân công và tuân thủ quy ước chung. Tình làng xóm…`
  - `Tình nghĩa lớn lên qua từng mùa vụ`
  - `Ở những nơi có tập quán đổi công, đến vụ cấy hay vụ gặt, người dân thường sang giúp nhau để kịp mùa. Hôm nay giúp nhà bên, ngày mai lại có n…`
  - _...và 23 đoạn khác_

### `/tet-viet-2027`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/tet-viet-2027
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/tet-viet-2027
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Tết Việt 2027 \| Deep Culture`
  - `en`: `Vietnamese Tet 2027 \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Không gian tôn vinh văn hóa Tết Việt 2027, trò chơi dân gian, thiệp chúc Xuân và kết nối cộng đồng người Việt khắp năm châu.`
  - `en`: `A space celebrating Vietnamese Tet 2027 culture, traditional Lunar New Year games, greeting cards, and Vietnamese communities worldwide.` 
- **Text tiếng Việt bị sót trên trang `en` (19 đoạn)**:
  - `Trang chủ`
  - `Tết Việt 2027`
  - `Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết`
  - `Những cái ôm siết chặt, nụ cười rạng rỡ của người thân khi gặp lại nhau sau những tháng ngày xa cách`
  - `TẾT NGUYÊN ĐÁN`
  - `Nhộn nhịp phố Tết: Người dân tấp nập sắm hoa, sắm Tết.`
  - `Du xuân chợ Bến Thành: Thướt tha tà áo dài truyền thống`
  - `Rộn ràng hội xuân: Văn nghệ truyền thống đón Tết Nguyên Đán`
  - `Giữ hồn Tết Việt: Quây quần gói bánh chưng bên bếp lửa hồng`
  - `Gieo quẻ 2027`
  - `Ẩm thực Tết Việt`
  - `Dọn nhà đón Tết`
  - `Nấu bánh chưng`
  - `Thiệp Tết`
  - `Ấm áp Tết sum vầy: Cả gia đình quây quần gói bánh chưng`
  - `Khoảnh khắc ấm cúng khi ông bà, cha mẹ cùng con cháu chung tay gói bánh chưng xanh, gìn giữ nét đẹp văn hóa`
  - `Rộn ràng múa lân: Tiếng cười rộn rã rước lộc đầu xuân`
  - `Hân hoan bánh chưng xanh: Lời chúc năm mới ấm no, sung túc`
  - `Xem thêm`

### `/van-hoa`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/en/van-hoa
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/van-hoa
- **HTTP Status**: `200` | **`<html lang>`**: `en`
- **So sánh `<title>`**:
  - `vi`: `Chủ đề văn hóa Việt Nam \| Deep Culture`
  - `en`: `Vietnamese Cultural Topics \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá di tích, làng nghề, bảo tàng, lễ hội, đời sống văn hóa, ẩm thực, văn hóa số, nghệ thuật và bản sắc các dân tộc Việt Nam trên Deep Culture.`
  - `en`: `Explore historical sites, craft villages, museums, festivals, cultural life, cuisine, digital culture, arts, and ethnic groups across Vietnam on Deep Culture.` 
- **Text tiếng Việt bị sót trên trang `en` (35 đoạn)**:
  - `Tràng An trong danh sách 100 di sản địa chất của IUGS`
  - `Côn Sơn Pagoda`
  - `Phước Lộc Pagoda`
  - `Hải Lâm Pagoda`
  - `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam`
  - `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc`
  - `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt`
  - `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín ngưỡng cầu mùa`
  - `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ`
  - `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài`
  - `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam`
  - `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người`
  - `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm`
  - `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp`
  - `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước năm 2030`
  - `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên`
  - `Ram bánh mướt Hà Tĩnh – Crispy and Soft in One Bite of Home`
  - `Hạ Long Squid Cake – The Sound of the Pestle Pounding Out the Flavor of the Quảng Ninh Sea`
  - `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc`
  - `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường`
  - _...và 15 đoạn khác_

## 3. So sánh Từ điển i18n (`data/i18n/vi.json` vs `data/i18n/en.json`)

### 3.1 Lỗi Critical (rỗng / lệch placeholder) (0)

_Không có lỗi._

### 3.2 Lỗi Major (thiếu key / chưa dịch / lệch thẻ HTML / sót tiếng Việt) (0)

_Không có lỗi._

### 3.3 Lỗi Minor (fallback tiếng Anh / khoảng trắng kép / dấu câu) (0)

_Không có lỗi._

## 4. Chuỗi Tiếng Việt Hardcode trong JS Bundle (ảnh hưởng giao diện client-side)

### Route `/chat` — `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js` (109 chuỗi)
- `).map(e=>e.trim()).filter(Boolean);for(let e=t.length-1;e>=0;e-=1){let a=t[e],i=a.replace(/^(?:tỉnh\|thành\s*phố\|tp\.?)\s+/i,`
- `).replace(/Đ/g,`
- `).replace(/đ/g,`
- `. T\xf4i c\xf3 thể gi\xfap bạn t\xecm kiếm, tra cứu nhanh về di t\xedch lịch sử, nguồn gốc lễ hội, tư liệu l\xe0ng nghề, ẩm thực truyền thốn…`
- `B\xe0 Rịa - Vũng T\xe0u`
- `B\xecnh Dương`
- `B\xecnh Phước`
- `B\xecnh Thuận`
- `B\xecnh Định`
- `Bạc Li\xeau`
- `Bắc Giang`
- `Bắc Kạn`
- `Bắc Ninh`
- `Bến Tre`
- `C\xe2u hỏi gợi \xfd tiếp theo`
- _...và 94 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### Route `/cong-dong/khoanh-khac` — `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js` (3 chuỗi)
- `Ph\xe2n trang khoảnh khắc`
- `Trang trước`
- `Tất cả khoảnh khắc`

### Route `/cong-dong` — `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js` (38 chuỗi)
- `54 d\xe2n tộc`
- `C\xe1c khoảnh khắc nổi bật`
- `Chơi ngay`
- `Chơi trực tiếp`
- `Giải tr\xed`
- `H\xf2a m\xecnh v\xe0o kh\xf4ng kh\xed Tết cổ truyền ấm c\xfang b\xean m\xe1i nh\xe0 xưa, c\xf9ng những ch\xfa m\xe8o đ\xe1ng y\xeau chuẩn bị…`
- `Học tiếng Việt c\xf9ng Tiếng Việt TV`
- `K\xfd ức Việt`
- `Kh\xe1m ph\xe1 Tết cổ truyền v\xe0 sắc m\xe0u 54 d\xe2n tộc Việt Nam qua c\xe1c tr\xf2 chơi tương t\xe1c, chơi trực tiếp ngay tr\xean Deep C…`
- `Kh\xe1m ph\xe1 trang phục & văn h\xf3a 54 d\xe2n tộc Việt Nam`
- `Kh\xe1m ph\xe1 trang phục truyền thống v\xe0 văn h\xf3a đặc sắc của 54 d\xe2n tộc Việt Nam, l\xe0m nhiệm vụ tương t\xe1c v\xe0 sưu tầm ảnh t…`
- `N\xean xoay ngang tr\xean điện thoại để c\xf3 trải nghiệm tốt nhất`
- `Sum vầy`
- `Sắc Việt \xb7 H\xe0nh tr\xecnh 54 d\xe2n tộc`
- `T\xecm địa điểm cần check-in`
- _...và 23 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### Route `/dong-chay-thoi-gian` — `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js` (34 chuỗi)
- `,{name:S.name},'Đ\xe3 bỏ lưu`
- `,{name:S.name},'Đ\xe3 lưu tư liệu đối chiếu`
- `,{name:S.name},'Đang tải ảnh đối chiếu`
- `AI ph\xe2n t\xedch h\xecnh dạng, chất liệu, hoa văn v\xe0 đối chiếu dữ liệu`
- `Bắt đầu kh\xe1m ph\xe1 d\xf2ng chảy`
- `C\xc1C ĐỊA ĐIỂM KH\xc1C`
- `Chưa c\xf3 dữ liệu`
- `Kh\xe1m ph\xe1 di sản qua từng dấu thời gian`
- `Kết nối tư liệu ảnh xưa v\xe0 ảnh nay th\xe0nh g\xf3c nh\xecn đối chiếu liền mạch`
- `So s\xe1nh với nguồn tư liệu v\xe0 chuy\xean gia để hiệu chỉnh kết quả`
- `T\xe1i hiện chuyển đổi`
- `Thu thập h\xecnh ảnh, tư liệu, m\xf4 tả hiện vật`
- `Tiếng Anh`
- `Tiếng Ba Lan`
- `Tiếng H\xe0n`
- _...và 19 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### Route `/ke-chuyen/bai-viet/[slug]` — `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js` (2 chuỗi)
- `B\xe0i viết li\xean quan`
- `C\xe1c b\xe0i viết, video v\xe0 infographic bi\xean tập trong chuy\xean mục Kể chuyện văn h\xf3a hiện được ph\xe1t h\xe0nh bằng tiếng Việt.`

### Route `(layout dùng chung mọi trang)` — `_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js` (4 chuỗi)
- `L\xean đầu trang`
- `Mở Trợ l\xfd Deep Culture`
- `Tiếng Việt`
- `Đ\xf3ng th\xf4ng b\xe1o`

### Route `(trang 404)` — `_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js` (23 chuỗi)
- `Kh\xf4ng t\xecm thấy nội dung y\xeau cầu`
- `Nội dung dự kiến ho\xe0n thiện`
- `Ph\xe2n hệ n\xe0y đang được đội ngũ Deep Culture ho\xe0n thiện giao diện v\xe0 chuẩn h\xf3a dữ liệu để sớm ra mắt ch\xednh thức.`
- `T\xednh năng đang ph\xe1t triển`
- `Tiếng Anh`
- `Tiếng Ba Lan`
- `Tiếng H\xe0n`
- `Tiếng Indonesia`
- `Tiếng L\xe0o`
- `Tiếng Nga`
- `Tiếng Nhật`
- `Tiếng Ph\xe1p`
- `Tiếng S\xe9c`
- `Tiếng T\xe2y Ban Nha`
- `Tiếng Th\xe1i`
- _...và 8 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### Route `/` — `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js` (25 chuỗi)
- `,{query:c.query},'T\xednh năng t\xecm kiếm`
- `BẢN ĐỒ VĂN H\xd3A SỐ`
- `Bản đồ văn h\xf3a số tương t\xe1c c\xe1c tỉnh, th\xe0nh phố Việt Nam`
- `Bật \xe2m thanh`
- `Chọn di t\xedch đối chiếu kh\xe1c`
- `Chọn tỉnh th\xe0nh hoặc quần đảo`
- `Hồ sơ văn ho\xe1`
- `K\xedch thước`
- `Kh\xf4i phục 100%`
- `Kh\xf4i phục khung nh\xecn bản đồ`
- `Ph\xf3ng to bản đồ`
- `QĐ. Ho\xe0ng Sa`
- `T\xean hiện vật`
- `T\xecm kiếm`
- `T\xecm kiếm di sản văn h\xf3a`
- _...và 10 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### Route `/tet-viet-2027` — `_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js` (16 chuỗi)
- `Tiếng Anh`
- `Tiếng Ba Lan`
- `Tiếng H\xe0n`
- `Tiếng Indonesia`
- `Tiếng L\xe0o`
- `Tiếng Nga`
- `Tiếng Nhật`
- `Tiếng Ph\xe1p`
- `Tiếng S\xe9c`
- `Tiếng T\xe2y Ban Nha`
- `Tiếng Th\xe1i`
- `Tiếng Trung giản thể`
- `Tiếng Việt`
- `Tiếng \xdd`
- `Tiếng Đức`
- _...và 1 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

## 5. Danh sách Trang `/van-hoa/*` có Lỗi Ngôn ngữ / Redirect (643/659 trang)

<details>
<summary>Mở danh sách đầy đủ các URL `/van-hoa/*` bị lẫn tiếng Việt hoặc lỗi (643 URLs)</summary>

| URL kiểm thử (`en`) | Status | `<title>` gốc (`vi`) | `<title>` hiện tại (`en`) | Chi tiết lỗi |
|---|---|---|---|---|
| https://v3-deepculture.vercel.app/en/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | `200` | `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - To…` | `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Na…` | Title VN: Có; Text VN lọt (12 đoạn): `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | `200` | `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người…` | `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người…` | Title VN: Có; Text VN lọt (7 đoạn): `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/bao-tang-an-giang | `200` | `Bảo tàng An Giang - An Giang \| Deep Culture` | `An Giang Museum - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1985` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-binh-an | `200` | `Chùa Bình An - An Giang \| Deep Culture` | `Binh An Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1960` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-hang | `200` | `Chùa Hang - An Giang \| Deep Culture` | `Hang Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Vĩnh Tế Ward, An Giang Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-huynh-dao | `200` | `Chùa Huỳnh Đạo - An Giang \| Deep Culture` | `Huynh Dao Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1996` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | `200` | `Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture` | `Chua Ong Bac (Bac De Mieu) - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1887` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phap-hoa | `200` | `Chùa Pháp Hoa - An Giang \| Deep Culture` | `Phap Hoa Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1928` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phat-quang | `200` | `Chùa Phật Quang - An Giang \| Deep Culture` | `Phat Quang Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1950` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phuoc-thanh | `200` | `Chùa Phước Thành - An Giang \| Deep Culture` | `Phước Thành Pagoda - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Phước Thành Pagoda - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-quang-te | `200` | `Chùa Quảng Tế - An Giang \| Deep Culture` | `Quang Te Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1950` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-serey-meang-kolsakor | `200` | `Chùa Serey Meang Kolsakor - An Giang \| Deep Culture` | `Serey Meang Kolsakor Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Hơn 100 năm tồn tại` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-van-duc | `200` | `Chùa Vạn Đức - An Giang \| Deep Culture` | `Van Duc Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1954` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-van-phuoc | `200` | `Chùa Vạn Phước - An Giang \| Deep Culture` | `Van Phuoc Pagoda - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1945` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/den-phat-ngoc | `200` | `Đền Phật Ngọc - An Giang \| Deep Culture` | `Jade Buddha Temple - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2011` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/dien-preah-vihear | `200` | `Điện Preah Vihear - An Giang \| Deep Culture` | `Preah Vihear Temple - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Huỳnh Đạo Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | `200` | `Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture` | `Lady Chúa Xứ Temple of Sam Mountain - An Giang \| Deep Cultu…` | Title VN: Có; Text VN lọt (10 đoạn): `Lady Chúa Xứ Temple of Sam Mountain - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/nha-tho-can-xay | `200` | `Nhà thờ Cần Xây - An Giang \| Deep Culture` | `Can Xay Church - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1919` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/tay-an-co-tu | `200` | `Tây An Cổ Tự - An Giang \| Deep Culture` | `Tây An Ancient Pagoda - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Tây An Ancient Pagoda - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/thien-vien-truc-lam-an-giang | `200` | `Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture` | `Truc Lam An Giang Zen Monastery - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2017` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/tinh-xa-buu-vien | `200` | `Tịnh Xá Bửu Viên - An Giang \| Deep Culture` | `Bửu Viên Tịnh Xá - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Bửu Viên Tịnh Xá - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/tinh-xa-ngoc-giang | `200` | `Tịnh Xá Ngọc Giang - An Giang \| Deep Culture` | `Ngoc Giang Tinh Xa - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Năm 1960` |
| https://v3-deepculture.vercel.app/en/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | `200` | `Wat Kal Bo Pruk (Chùa Ba Thê) - An Giang \| Deep Culture` | `Wat Kal Bo Pruk (Ba The Pagoda) - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Tịnh Xá Bửu Viên` |
| https://v3-deepculture.vercel.app/en/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham | `200` | `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - To…` | `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Na…` | Title VN: Có; Text VN lọt (15 đoạn): `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | `200` | `Bánh đa cua Hải Phòng – sắc đỏ đậm đà của đất Cảng - Hải Phò…` | `Hai Phong Crab Rice Noodle Soup – the deep red hue of the Po…` | Title VN: Không; Text VN lọt (8 đoạn): `Hải Phòng Crab Rice Noodle Soup – The Deep Red Hue of the Port City` |
| https://v3-deepculture.vercel.app/en/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do | `200` | `Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Huế \| Deep Cultur…` | `BÚN BÒ HUẾ - TINH HOA ẨM THỰC ĐẤT CỐ ĐÔ - Hue \| Deep Cultur…` | Title VN: Có; Text VN lọt (18 đoạn): `BÚN BÒ HUẾ - TINH HOA ẨM THỰC ĐẤT CỐ ĐÔ - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | `200` | `Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Đắk …` | `BÚN ĐỎ BUÔN MA THUỘT - SẮC ẤM CỦA PHỐ NÚI LÚC LÊN ĐÈN - Dak …` | Title VN: Có; Text VN lọt (25 đoạn): `BÚN ĐỎ BUÔN MA THUỘT - SẮC ẤM CỦA PHỐ NÚI LÚC LÊN ĐÈN - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | `200` | `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - …` | `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - …` | Title VN: Có; Text VN lọt (17 đoạn): `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | `200` | `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Toàn quố…` | `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Nationwi…` | Title VN: Có; Text VN lọt (17 đoạn): `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | `200` | `Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Toàn qu…` | `Cai Luong: A Stage That Tells Life's Stories Through Vong Co…` | Title VN: Không; Text VN lọt (18 đoạn): `Cải lương in its early days` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc | `200` | `BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC…` | `CAO BANG BANH CUON CANH - THE WARM FLAVOR OF THE MOUNTAINOUS…` | Title VN: Không; Text VN lọt (20 đoạn): `Unlike bánh cuốn in many localities, which is usually enjoyed with mixed fish sauce, bánh …` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/bao-tang-tinh-cao-bang | `200` | `Bảo Tàng Tỉnh Cao Bằng - Cao Bằng \| Deep Culture` | `Cao Bang Provincial Museum - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2000` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/chua-pho-cu | `200` | `Chùa Phố Cũ - Cao Bằng \| Deep Culture` | `Phố Cũ Pagoda - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Phố Cũ Pagoda - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/den-ky-sam | `200` | `Đền Kỳ Sầm - Cao Bằng \| Deep Culture` | `Ky Sam Temple - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Nửa sau thế kỷ XI (thời Lý)` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/den-mau-ngoc-thanh | `200` | `Đền Mẫu Ngọc Thanh - Cao Bằng \| Deep Culture` | `Ngoc Thanh Mother Temple - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Mạc (theo tương truyền); tôn tạo năm 1993 và 2005` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | `200` | `Di tích thảm sát Tổng Chúp - Cao Bằng \| Deep Culture` | `Tổng Chúp Massacre Relic - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Tổng Chúp Massacre Relic - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/dia-diem-luu-niem-dong-chi-hoang-dinh-giong | `200` | `Địa điểm lưu niệm đồng chí Hoàng Đình Giong - Cao Bằng \| De…` | `Memorial Site of Comrade Hoàng Đình Giong - Cao Bang \| Deep…` | Title VN: Có; Text VN lọt (13 đoạn): `Memorial Site of Comrade Hoàng Đình Giong - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin | `200` | `Khu di tích lịch sử Nặm Lìn - Cao Bằng \| Deep Culture` | `Nam Lin Historical Relic Site - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `1930 (thành lập Chi bộ Đảng đầu tiên 01/4/1930)` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/lang-huong-phia-thap | `200` | `Làng hương Phia Thắp - Cao Bằng \| Deep Culture` | `Phia Thap Incense Village - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Lâu đời (>100 năm); công nhận làng nghề 2021` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | `200` | `Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture` | `Dìa Trên Paper Making Village - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Dìa Trên Paper Making Village - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri | `200` | `Làng nghề làm ngói đất nung Lũng Rì - Cao Bằng \| Deep Cultu…` | `Lũng Rì Terracotta Tile Craft Village - Cao Bang \| Deep Cul…` | Title VN: Có; Text VN lọt (14 đoạn): `Lũng Rì Terracotta Tile Craft Village - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/cao-bang/lang-nghe-ren-phuc-sen | `200` | `Làng nghề rèn Phúc Sen - Cao Bằng \| Deep Culture` | `Phuc Sen Forging Craft Village - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Cuối thế kỷ XVI – đầu XVII (>300 năm)` |
| https://v3-deepculture.vercel.app/en/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | `200` | `Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quản…` | `Hạ Long Squid Cake – The Sound of the Pestle Pounding Out th…` | Title VN: Có; Text VN lọt (18 đoạn): `Hạ Long Squid Cake – The Sound of the Pestle Pounding Out the Flavor of the Quảng Ninh Sea…` |
| https://v3-deepculture.vercel.app/en/van-hoa/com-tu-le-yen-bai-huong-nep-non-duoi-chan-deo-khau-pha | `200` | `Cốm Tú Lệ Yên Bái - Hương Nếp Non Dưới Chân Đèo Khau Phạ - L…` | `CỐM TÚ LỆ YÊN BÁI - HƯƠNG NẾP NON DƯỚI CHÂN ĐÈO KHAU PHẠ - L…` | Title VN: Có; Text VN lọt (23 đoạn): `CỐM TÚ LỆ YÊN BÁI - HƯƠNG NẾP NON DƯỚI CHÂN ĐÈO KHAU PHẠ - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/bao-tang-ho-chi-minh | `200` | `Bảo tàng Hồ Chí Minh - Đà Nẵng \| Deep Culture` | `Ho Chi Minh Museum - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1976` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/bao-tang-my-thuat-da-nang | `200` | `Bảo tàng Mỹ thuật Đà Nẵng - Đà Nẵng \| Deep Culture` | `Da Nang Museum of Fine Arts - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2014` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-bat-nha | `200` | `Chùa Bát Nhã - Đà Nẵng \| Deep Culture` | `Bat Nha Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1949` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-linh-ung-bai-but | `200` | `Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture` | `Linh Ung Pagoda - Bai But - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2004` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | `200` | `Chùa Linh Ứng - Ngũ Hành Sơn - Đà Nẵng \| Deep Culture` | `Linh Ung Pagoda - Marble Mountains - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Nửa đầu thế kỷ XVII` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-my-khe | `200` | `Chùa Mỹ Khê - Đà Nẵng \| Deep Culture` | `My Khe Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1902` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-nam-hai | `200` | `Chùa Nam Hải - Đà Nẵng \| Deep Culture` | `Nam Hai Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1968` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-nam-son | `200` | `Chùa Nam Sơn - Đà Nẵng \| Deep Culture` | `Nam Son Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1962` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-phap-bao | `200` | `Chùa Pháp Bảo - Đà Nẵng \| Deep Culture` | `Phap Bao Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1936` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-phap-lam | `200` | `Chùa Pháp Lâm - Đà Nẵng \| Deep Culture` | `Phap Lam Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1934` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-pho-da | `200` | `Chùa Phổ Đà - Đà Nẵng \| Deep Culture` | `Pho Da Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1915` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-pho-quang | `200` | `Chùa Phổ Quang - Đà Nẵng \| Deep Culture` | `Pho Quang Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1956` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-phuoc-lam | `200` | `Chùa Phước Lâm - Đà Nẵng \| Deep Culture` | `Phuoc Lam Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Cuối thế kỷ XVII (khoảng giữa những năm 1690)` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-quan-the-am | `200` | `Chùa Quán Thế Âm - Đà Nẵng \| Deep Culture` | `Quan The Am Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1957` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-quang-minh | `200` | `Chùa Quang Minh - Đà Nẵng \| Deep Culture` | `Quang Minh Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `412 Tôn Đức Thắng Street, Hòa Khánh Ward, Đà Nẵng City` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-tam-thai | `200` | `Chùa Tam Thai - Đà Nẵng \| Deep Culture` | `Tam Thai Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1630` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-thai-son | `200` | `Chùa Thái Sơn - Đà Nẵng \| Deep Culture` | `Thai Son Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Nửa sau thế kỷ XX` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-tu-tam | `200` | `Chùa Từ Tâm - Đà Nẵng \| Deep Culture` | `Tu Tam Pagoda - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Linh Ứng - Ngũ Hành Sơn Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/dong-quan-am | `200` | `Động Quan Âm - Đà Nẵng \| Deep Culture` | `Quan Am Cave - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1956` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/hoi-quan-hai-nam | `200` | `Hội quán Hải Nam - Đà Nẵng \| Deep Culture` | `Hainan Assembly Hall - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1875` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/hoi-quan-phuoc-kien | `200` | `Hội quán Phước Kiến - Đà Nẵng \| Deep Culture` | `Phước Kiến Assembly Hall - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Phước Kiến Assembly Hall - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son | `200` | `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Đà N…` | `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Da N…` | Title VN: Có; Text VN lọt (32 đoạn): `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/pho-co-hoi-an | `200` | `Phố cổ Hội An - Đà Nẵng \| Deep Culture` | `Hoi An Ancient Town - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Cuối thế kỷ XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/thien-vien-bo-de | `200` | `Thiền Viện Bồ Đề - Đà Nẵng \| Deep Culture` | `Bồ Đề Zen Monastery - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Bồ Đề Zen Monastery - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/tinh-xa-ngoc-cam | `200` | `Tịnh Xá Ngọc Cẩm - Đà Nẵng \| Deep Culture` | `Ngoc Cam Tinh Xa - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 1962` |
| https://v3-deepculture.vercel.app/en/van-hoa/da-nang/to-dinh-van-duc | `200` | `Tổ đình Vạn Đức - Đà Nẵng \| Deep Culture` | `Van Duc Ancestral Temple - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Nửa cuối thế kỷ XVII` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/bao-tang-phu-yen | `200` | `Bảo tàng Phú Yên - Đắk Lắk \| Deep Culture` | `Phu Yen Museum - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Năm 1997` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-bao-lam | `200` | `Chùa Bảo Lâm - Đắk Lắk \| Deep Culture` | `Bảo Lâm Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Bảo Lâm Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-bao-tinh | `200` | `Chùa Bảo Tịnh - Đắk Lắk \| Deep Culture` | `Bảo Tịnh Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Bảo Tịnh Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-canh-phuoc | `200` | `Chùa Cảnh Phước - Đắk Lắk \| Deep Culture` | `Cảnh Phước Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Cảnh Phước Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-co-lam-hoi-ton | `200` | `Chùa Cổ Lâm Hội Tôn - Đắk Lắk \| Deep Culture` | `Cổ Lâm Hội Tôn Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Cổ Lâm Hội Tôn Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-hoa-son | `200` | `Chùa Hòa Sơn - Đắk Lắk \| Deep Culture` | `Hòa Sơn Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Hòa Sơn Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-huong-tich | `200` | `Chùa Hương Tích - Đắk Lắk \| Deep Culture` | `Hương Tích Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Hương Tích Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-khanh-son | `200` | `Chùa Khánh Sơn - Đắk Lắk \| Deep Culture` | `Khánh Sơn Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Khánh Sơn Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-long-thanh | `200` | `Chùa Long Thạnh - Đắk Lắk \| Deep Culture` | `Long Thạnh Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Long Thạnh Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-nghia-phu | `200` | `Chùa Nghĩa Phú - Đắk Lắk \| Deep Culture` | `Nghia Phu Pagoda - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-phuoc-quang | `200` | `Chùa Phước Quang - Đắk Lắk \| Deep Culture` | `Phước Quang Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Phước Quang Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-tan-binh | `200` | `Chùa Tân Bình - Đắk Lắk \| Deep Culture` | `Tan Binh Pagoda - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đắk Lắk \| Deep Culture` | `Thanh Luong Pagoda - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1960` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-thien-hung-chua-cat | `200` | `Chùa Thiên Hưng (Chùa Cát) - Đắk Lắk \| Deep Culture` | `Thien Hung Pagoda (Cat Pagoda) - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-trieu-ton | `200` | `Chùa Triều Tôn - Đắk Lắk \| Deep Culture` | `Triều Tôn Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Triều Tôn Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-tu-quang | `200` | `Chùa Từ Quang - Đắk Lắk \| Deep Culture` | `Từ Quang Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Từ Quang Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/chua-xuan-van | `200` | `Chùa Xuân Vân - Đắk Lắk \| Deep Culture` | `Xuân Vân Pagoda - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (12 đoạn): `Xuân Vân Pagoda - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/den-tho-luong-van-chanh | `200` | `Đền thờ Lương Văn Chánh - Đắk Lắk \| Deep Culture` | `Lương Văn Chánh Temple - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Lương Văn Chánh Temple - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/ho-son-co-tu | `200` | `Hồ Sơn Cổ Tự - Đắk Lắk \| Deep Culture` | `Hồ Sơn Ancient Temple - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Hồ Sơn Ancient Temple - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/nha-tho-mang-lang | `200` | `Nhà thờ Mằng Lăng - Đắk Lắk \| Deep Culture` | `Mằng Lăng Church - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Mằng Lăng Church - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | `200` | `Thiền viện Trúc Lâm Phú Yên - Đắk Lắk \| Deep Culture` | `Truc Lam Phu Yen Zen Monastery - Dak Lak \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 2018` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | `200` | `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc -…` | `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc -…` | Title VN: Có; Text VN lọt (17 đoạn): `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-quan-ho-bac-ninh-tieng-hat-giao-duyen-lam-nen-hon-cot-kinh-bac | `200` | `Dân ca Quan họ Bắc Ninh - Tiếng hát giao duyên làm nên hồn c…` | `Vietnamese Cultural Topics \| Deep Culture` | Title VN: Không; Text VN lọt (35 đoạn): `Tràng An trong danh sách 100 di sản địa chất của IUGS` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | `200` | `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian …` | `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian …` | Title VN: Có; Text VN lọt (18 đoạn): `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian - Ha Tinh, Nghe An \| Deep Cul…` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | `200` | `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường …` | `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường …` | Title VN: Có; Text VN lọt (43 đoạn): `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn - Ha Tinh, Quang Tri \| De…` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-e-de-nhung-con-thuyen-go-dai-neo-giua-dai-ngan-tay-nguyen | `200` | `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây…` | `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây…` | Title VN: Có; Text VN lọt (25 đoạn): `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây Nguyên - Nationwide \| Deep C…` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | `200` | `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Toàn quốc \…` | `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Nationwide …` | Title VN: Có; Text VN lọt (27 đoạn): `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | `200` | `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Sơn …` | `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Son …` | Title VN: Có; Text VN lọt (23 đoạn): `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | `200` | `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Toàn q…` | `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Nation…` | Title VN: Có; Text VN lọt (16 đoạn): `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | `200` | `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MI…` | `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MI…` | Title VN: Có; Text VN lọt (31 đoạn): `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MIỀN NÚI BẮC BỘ - Phu Tho \| Dee…` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-che-can | `200` | `Bản Che Căn - Điện Biên \| Deep Culture` | `Ban Che Can - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Có trước năm 1954` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-long | `200` | `Bản Lồng - Điện Biên \| Deep Culture` | `Ban Long - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Đã có từ lâu đời` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-men | `200` | `Bản Mển - Điện Biên \| Deep Culture` | `Ban Men - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Nhiều thế kỷ trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | `200` | `Bản Văn hóa Du lịch Phiêng Lơi - Điện Biên \| Deep Culture` | `Phieng Loi Cultural Tourism Village - Dien Bien \| Deep Cult…` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1969` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/bao-tang-chien-thang | `200` | `Bảo tàng Chiến thắng - Điện Biên \| Deep Culture` | `Victory Museum - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2012` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/chua-linh-quang | `200` | `Chùa Linh Quang - Điện Biên \| Deep Culture` | `Linh Quang Pagoda - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Nhiều thế kỷ trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/chua-linh-son | `200` | `Chùa Linh Sơn - Điện Biên \| Deep Culture` | `Linh Son Pagoda - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2014` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/den-hoang-cong-chat | `200` | `Đền Hoàng Công Chất - Điện Biên \| Deep Culture` | `Hoang Cong Chat Temple - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thế kỷ 17` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | `200` | `Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ - Điện Biên \…` | `Martyrs' Temple at Dien Bien Phu Battlefield - Dien Bien \| …` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2022` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-a1 | `200` | `Đồi A1 - Điện Biên \| Deep Culture` | `Hill A1 - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1954` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-d1 | `200` | `Đồi D1 - Điện Biên \| Deep Culture` | `D1 Hill - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1953` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/doi-him-lam | `200` | `Đồi Him Lam - Điện Biên \| Deep Culture` | `Him Lam Hill - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1954` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | `200` | `Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ - Điện Biên \| De…` | `Command Bunker of the Dien Bien Phu Fortified Group - Dien B…` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1954` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | `200` | `Khu Tưởng niệm Chủ tịch Hồ Chí Minh Đồi E1, E2 - Điện Biên \…` | `President Ho Chi Minh Memorial Site, Hills E1 and E2 - Dien …` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2026` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/nghia-trang-liet-si | `200` | `Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture` | `Martyrs Cemetery - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1958` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | `200` | `Sở chỉ huy Chiến dịch Điện Biên Phủ - Điện Biên \| Deep Cult…` | `Dien Bien Phu Campaign Headquarters - Dien Bien \| Deep Cult…` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1953` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/thanh-ban-phu | `200` | `Thành Bản Phủ - Điện Biên \| Deep Culture` | `Ban Phu Citadel - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thế kỷ 17` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tran-dia-phao-105mm | `200` | `Trận địa Pháo 105mm - Điện Biên \| Deep Culture` | `105mm Artillery Position - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Văn hóa Du lịch Phiêng Lơi Village` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/trung-tam-de-khang-him-lam | `200` | `Trung tâm Đề kháng Him Lam - Điện Biên \| Deep Culture` | `Him Lam Resistance Center - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1953` |
| https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tuong-dai-keo-phao | `200` | `Tượng đài Kéo Pháo - Điện Biên \| Deep Culture` | `Keo Phao Monument - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2009` |
| https://v3-deepculture.vercel.app/en/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | `200` | `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thá…` | `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thá…` | Title VN: Có; Text VN lọt (19 đoạn): `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thái - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-buu-duc | `200` | `Chùa Bửu Đức - Đồng Nai \| Deep Culture` | `Buu Duc Pagoda - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Văn Miếu Trấn Biên` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-co-dam | `200` | `Chùa Cồ Đàm - Đồng Nai \| Deep Culture` | `Cồ Đàm Temple - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Cồ Đàm Temple - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-dai-giac | `200` | `Chùa Đại Giác - Đồng Nai \| Deep Culture` | `Đại Giác Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Đại Giác Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-dai-phuoc | `200` | `Chùa Đại Phước - Đồng Nai \| Deep Culture` | `Đại Phước Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Đại Phước Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | `200` | `Chùa Ông - Thất Phủ Cổ Miếu - Đồng Nai \| Deep Culture` | `Ông Pagoda - Thất Phủ Ancient Shrine - Dong Nai \| Deep Cult…` | Title VN: Có; Text VN lọt (19 đoạn): `Ông Pagoda - Thất Phủ Ancient Shrine - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phap-bao | `200` | `Chùa Pháp Bảo - Đồng Nai \| Deep Culture` | `Phap Bao Pagoda - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (1 đoạn): `Năm 1972` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phap-hoa-long-thanh | `200` | `Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture` | `Phap Hoa Long Thanh Pagoda - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1966` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phuc-lam | `200` | `Chùa Phúc Lâm - Đồng Nai \| Deep Culture` | `Phúc Lâm Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Phúc Lâm Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-quoc-an-khai-tuong | `200` | `Chùa Quốc Ân Khải Tường - Đồng Nai \| Deep Culture` | `Quoc An Khai Tuong Pagoda - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2013` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đồng Nai \| Deep Culture` | `Thanh Lương Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Thanh Lương Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-tinh-nghiem | `200` | `Chùa Tịnh Nghiêm - Đồng Nai \| Deep Culture` | `Tịnh Nghiêm Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Tịnh Nghiêm Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-vien-giac | `200` | `Chùa Viên Giác - Đồng Nai \| Deep Culture` | `Viên Giác Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Viên Giác Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/den-tho-nguyen-huu-canh | `200` | `Đền thờ Nguyễn Hữu Cảnh - Đồng Nai \| Deep Culture` | `Nguyen Huu Canh Temple - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Khoảng năm 1700–1701` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/hien-lam-son-tu | `200` | `Hiển Lâm Sơn Tự - Đồng Nai \| Deep Culture` | `Hiển Lâm Sơn Pagoda - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Hiển Lâm Sơn Pagoda - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/hoang-an-co-tu | `200` | `Hoàng Ân Cổ Tự - Đồng Nai \| Deep Culture` | `Hoang An Ancient Temple - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1726` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | `200` | `Khu di tích lịch sử Đình Tân Lân - Đồng Nai \| Deep Culture` | `Tan Lan Communal House Historical Relic Site - Dong Nai \| D…` | Title VN: Không; Text VN lọt (7 đoạn): `Thời vua Minh Mạng (khoảng đầu thế kỷ XIX; dời về vị trí hiện nay vào năm 1906)` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | `200` | `Nhà thờ Giáo xứ Đông Vinh - Đồng Nai \| Deep Culture` | `Dong Vinh Parish Church - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 2002` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | `200` | `Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture` | `Truc Lam Tri Duc Zen Monastery - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Khoảng những năm 2010–2011` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/tinh-xa-ngoc-dang | `200` | `Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture` | `Ngoc Dang Tinh Xa - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Những năm 1930–1940` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/to-dinh-long-thien | `200` | `Tổ đình Long Thiền - Đồng Nai \| Deep Culture` | `Long Thiền Ancestral Temple - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Long Thiền Ancestral Temple - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/van-mieu-tran-bien | `200` | `Văn Miếu Trấn Biên - Đồng Nai \| Deep Culture` | `Trấn Biên Temple of Literature - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Trấn Biên Temple of Literature - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/buu-lam-co-tu | `200` | `Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture` | `Bửu Lâm Ancient Temple - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Bửu Lâm Ancient Temple - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-buu-lam-chua-to | `200` | `Chùa Bửu Lâm - Chùa Tổ - Đồng Tháp \| Deep Culture` | `Buu Lam Pagoda - Ancestral Pagoda - Dong Thap \| Deep Cultur…` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng năm 1694 (không chắc chắn)` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-hoa-long | `200` | `Chùa Hòa Long - Đồng Tháp \| Deep Culture` | `Hòa Long Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Hòa Long Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-hung-thien | `200` | `Chùa Hưng Thiền - Đồng Tháp \| Deep Culture` | `Hung Thien Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1920` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-huong-sa-dec | `200` | `Chùa Hương Sa Đéc - Đồng Tháp \| Deep Culture` | `Huong Sa Dec Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1838` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-lien-hoa | `200` | `Chùa Liên Hoa - Đồng Tháp \| Deep Culture` | `Lien Hoa Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 2016` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-linh-quang | `200` | `Chùa Linh Quang - Đồng Tháp \| Deep Culture` | `Linh Quang Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1879` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-phat-an | `200` | `Chùa Phật Ân - Đồng Tháp \| Deep Culture` | `Phat An Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1950` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-sac-tu-linh-thuu | `200` | `Chùa Sắc Tứ Linh Thứu - Đồng Tháp \| Deep Culture` | `Sắc Tứ Linh Thứu Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Sắc Tứ Linh Thứu Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-sac-tu-long-an | `200` | `Chùa Sắc Tứ Long An - Đồng Tháp \| Deep Culture` | `Long An Sắc Tứ Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Long An Sắc Tứ Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đồng Tháp \| Deep Culture` | `Thanh Lương Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Thanh Lương Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-vinh-trang | `200` | `Chùa Vĩnh Tràng - Đồng Tháp \| Deep Culture` | `Vĩnh Tràng Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Vĩnh Tràng Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | `200` | `Di tích lịch sử Rạch Gầm - Xoài Mút - Đồng Tháp \| Deep Cult…` | `Rach Gam - Xoai Mut Historical Site - Dong Thap \| Deep Cult…` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2001` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | `200` | `Khu Di tích Chiến thắng Ấp Bắc - Đồng Tháp \| Deep Culture` | `Ap Bac Victory Relic Site - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1963` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | `200` | `Khu tưởng niệm Nguyễn Sinh Sắc - Đồng Tháp \| Deep Culture` | `Nguyen Sinh Sac Memorial Site - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1977` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/kien-an-cung | `200` | `Kiến An Cung - Đồng Tháp \| Deep Culture` | `Kien An Cung - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1924` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/linh-son-co-tu | `200` | `Linh Sơn Cổ Tự - Đồng Tháp \| Deep Culture` | `Linh Sơn Ancient Pagoda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Linh Sơn Ancient Pagoda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/nha-tho-duc-me-vo-nhiem-nguyen-toi | `200` | `Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội - Đồng Tháp \| Deep Cultu…` | `Immaculate Conception Cathedral - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1906` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/phap-bao-tu-theravada | `200` | `Pháp Bảo Tự - Theravāda - Đồng Tháp \| Deep Culture` | `Phap Bao Theravada Pagoda - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `44/448 Lý Thường Kiệt Street, Đạo Thạnh Ward, Đồng Tháp Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/thien-vien-truc-lam-chanh-giac | `200` | `Thiền viện Trúc Lâm Chánh Giác - Đồng Tháp \| Deep Culture` | `Truc Lam Chánh Giác Zen Monastery - Dong Thap \| Deep Cultur…` | Title VN: Có; Text VN lọt (11 đoạn): `Truc Lam Chánh Giác Zen Monastery - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/to-dinh-phuoc-lam | `200` | `Tổ đình Phước Lâm - Đồng Tháp \| Deep Culture` | `To Dinh Phuoc Lam - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1868` |
| https://v3-deepculture.vercel.app/en/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | `200` | `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ -…` | `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ -…` | Title VN: Có; Text VN lọt (26 đoạn): `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | `200` | `Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm…` | `Encountering the Flavors of Three Regions on a Journey to Di…` | Title VN: Không; Text VN lọt (15 đoạn): `Meeting three regions of flavor on a journey to discover Ninh Bình's culinary culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/bao-tang-gia-lai | `200` | `Bảo tàng Gia Lai - Gia Lai \| Deep Culture` | `Gia Lai Museum - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1985` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/bao-tang-quang-trung | `200` | `Bảo tàng Quang Trung - Gia Lai \| Deep Culture` | `Quang Trung Museum - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1977` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-bich-nam | `200` | `Chùa Bích Nam - Gia Lai \| Deep Culture` | `Bich Nam Pagoda - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-giac-hai | `200` | `Chùa Giác Hải - Gia Lai \| Deep Culture` | `Giác Hải Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Giác Hải Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-hien-nam | `200` | `Chùa Hiển Nam - Gia Lai \| Deep Culture` | `Hiển Nam Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Hiển Nam Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-huong-mai | `200` | `Chùa Hương Mai - Gia Lai \| Deep Culture` | `Hương Mai Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Hương Mai Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-linh-son | `200` | `Chùa Linh Sơn - Gia Lai \| Deep Culture` | `Linh Sơn Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Linh Sơn Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-long-khanh | `200` | `Chùa Long Khánh - Gia Lai \| Deep Culture` | `Long Khánh Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Long Khánh Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-long-phuoc | `200` | `Chùa Long Phước - Gia Lai \| Deep Culture` | `Long Phước Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Long Phước Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-minh-tinh | `200` | `Chùa Minh Tịnh - Gia Lai \| Deep Culture` | `Minh Tịnh Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Minh Tịnh Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-nguyen-hue | `200` | `Chùa Nguyễn Huệ - Gia Lai \| Deep Culture` | `Nguyen Hue Pagoda - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-ong-nhieu | `200` | `Chùa Ông Nhiêu - Gia Lai \| Deep Culture` | `Ông Nhiêu Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Ông Nhiêu Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | `200` | `Chùa Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Culture` | `Ong Nui Pagoda (Linh Phong Zen Pagoda) - Gia Lai \| Deep Cul…` | Title VN: Không; Text VN lọt (14 đoạn): `Cát Tiến Commune, Gia Lai Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-pho-minh | `200` | `Chùa Phổ Minh - Gia Lai \| Deep Culture` | `Phổ Minh Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Phổ Minh Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-phuoc-sa | `200` | `Chùa Phước Sa - Gia Lai \| Deep Culture` | `Phước Sa Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Phước Sa Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-tam-an | `200` | `Chùa Tâm Ấn - Gia Lai \| Deep Culture` | `Tâm Ấn Pagoda - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Tâm Ấn Pagoda - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-thap-thap | `200` | `Chùa Thập Tháp - Gia Lai \| Deep Culture` | `Thap Thap Pagoda - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1683` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-thien-hung | `200` | `Chùa Thiên Hưng - Gia Lai \| Deep Culture` | `Thien Hung Pagoda - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 2000` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-tinh-quang | `200` | `Chùa Tịnh Quang - Gia Lai \| Deep Culture` | `Tịnh Quang Temple - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Tịnh Quang Temple - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-van-son | `200` | `Chùa Vân Sơn - Gia Lai \| Deep Culture` | `Van Son Pagoda - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1960` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/mo-thi-si-han-mac-tu | `200` | `Mộ thi sĩ Hàn Mặc Tử - Gia Lai \| Deep Culture` | `Tomb of Poet Hàn Mặc Tử - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Tomb of Poet Hàn Mặc Tử - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/nha-tho-long-song | `200` | `Nhà thờ Lòng Sông - Gia Lai \| Deep Culture` | `Lòng Sông Church - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Lòng Sông Church - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/thap-doi | `200` | `Tháp đôi - Gia Lai \| Deep Culture` | `Twin Towers - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1980` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/tinh-xa-ngoc-hoa | `200` | `Tịnh Xá Ngọc Hòa - Gia Lai \| Deep Culture` | `Ngọc Hòa Buddhist Monastery - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Ngọc Hòa Buddhist Monastery - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/to-dinh-son-long | `200` | `Tổ Đình Sơn Long - Gia Lai \| Deep Culture` | `Son Long Patriarchal Temple - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1684` |
| https://v3-deepculture.vercel.app/en/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | `200` | `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Ph…` | `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Ph…` | Title VN: Có; Text VN lọt (20 đoạn): `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | `200` | `Giữ lửa làng nghề đúc đồng Lộng Thượng - Hưng Yên \| Deep Cu…` | `Keeping the Fire of the Lộng Thượng Bronze Casting Craft Vil…` | Title VN: Có; Text VN lọt (2 đoạn): `Keeping the Fire of the Lộng Thượng Bronze Casting Craft Village - Hung Yen \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi-tp-hcm-vao-top-50-thanh-pho-tot-nhat-nam-2026 | `200` | `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Toàn…` | `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Nati…` | Title VN: Có; Text VN lọt (16 đoạn): `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-chu-quyen | `200` | `Chùa Chu Quyến - Hà Nội \| Deep Culture` | `Chu Quyen Pagoda - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Khoảng năm Thành Thái thứ 5, năm 1893` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-mot-cot | `200` | `Chùa Một Cột - Hà Nội \| Deep Culture` | `One Pillar Pagoda - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1049` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-quan-su | `200` | `Chùa Quán Sứ - Hà Nội \| Deep Culture` | `Quán Sứ Pagoda - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Quán Sứ Pagoda - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-tay-phuong | `200` | `Chùa Tây Phương - Hà Nội \| Deep Culture` | `Tay Phuong Pagoda - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Mạc (1547–1561)` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-thay | `200` | `Chùa Thầy - Hà Nội \| Deep Culture` | `Thầy Pagoda - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (12 đoạn): `Thầy Pagoda - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-bach-ma | `200` | `Đền Bạch Mã - Hà Nội \| Deep Culture` | `Bạch Mã Temple - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (10 đoạn): `Bạch Mã Temple - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-kim-lien | `200` | `Đền Kim Liên - Hà Nội \| Deep Culture` | `Kim Lien Temple - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1509` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-quan-thanh | `200` | `Đền Quán Thánh - Hà Nội \| Deep Culture` | `Quán Thánh Temple - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Quán Thánh Temple - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-voi-phuc | `200` | `Đền Voi Phục - Hà Nội \| Deep Culture` | `Voi Phuc Temple - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1065` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/di-tich-thanh-co-loa | `200` | `Di tích Thành Cổ Loa - Hà Nội \| Deep Culture` | `Co Loa Citadel Relic - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng năm 208 TCN` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/dinh-tay-dang | `200` | `Đình Tây Đằng - Hà Nội \| Deep Culture` | `Tay Dang Communal House - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `thời Lê Trung Hưng (Khoảng cuối thế kỷ XVI – đầu thế kỷ XVII)` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/ho-guom-den-ngoc-son | `200` | `Hồ Gươm - Đền Ngọc Sơn - Hà Nội \| Deep Culture` | `Ho Guom - Ngoc Son Temple - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỷ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/hoang-thanh-thang-long | `200` | `Hoàng thành Thăng Long - Hà Nội \| Deep Culture` | `Thăng Long Imperial Citadel - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (12 đoạn): `Thăng Long Imperial Citadel - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | `200` | `Khu di tích quốc gia đặc biệt Đền Sóc - Hà Nội \| Deep Cultu…` | `Special National Relic Site of Soc Temple - Hanoi \| Deep Cu…` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Tiền Lê (năm 980)` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-co-duong-lam | `200` | `Làng cổ Đường Lâm - Hà Nội \| Deep Culture` | `Duong Lam Ancient Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng thế kỷ IX` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-cuu | `200` | `Làng Cựu - Hà Nội \| Deep Culture` | `Lang Cuu Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Khoảng cuối thế kỷ XIX – đầu thế kỷ XX` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-dong-ngac | `200` | `Làng Đông Ngạc - Hà Nội \| Deep Culture` | `Dong Ngac Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thời Lê Trung Hưng` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-gom-bat-trang | `200` | `Làng Gốm Bát Tràng - Hà Nội \| Deep Culture` | `Bat Trang Ceramic Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Khoảng thế kỷ XIV–XV` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-kham-trai-chuyen-my | `200` | `Làng khảm trai Chuyên Mỹ - Hà Nội \| Deep Culture` | `Chuyên Mỹ Mother-of-Pearl Inlay Village - Hanoi \| Deep Cult…` | Title VN: Có; Text VN lọt (11 đoạn): `Chuyên Mỹ Mother-of-Pearl Inlay Village - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-lua-van-phuc | `200` | `Làng lụa Vạn Phúc - Hà Nội \| Deep Culture` | `Van Phuc Silk Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỷ IX` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | `200` | `Làng rối nước Đào Thục - Hà Nội \| Deep Culture` | `Dao Thuc Water Puppet Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Thời Hậu Lê, hơn 300 năm trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/lang-uoc-le | `200` | `Làng Ước Lễ - Hà Nội \| Deep Culture` | `Uoc Le Village - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Mạc (thế kỷ XVI)` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/nha-tho-lon-ha-noi | `200` | `Nhà thờ Lớn Hà Nội - Hà Nội \| Deep Culture` | `Hanoi Cathedral - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Quán Sứ Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/nha-tu-hoa-lo | `200` | `Nhà tù Hỏa Lò - Hà Nội \| Deep Culture` | `Hoa Lo Prison - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1896` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | `200` | `QT Ba Đình - Phủ Chủ Tịch - Lăng Bác - Hà Nội \| Deep Cultur…` | `Ba Dinh Square - Presidential Palace - Ho Chi Minh Mausoleum…` | Title VN: Không; Text VN lọt (3 đoạn): `Quán Thánh Temple` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/thanh-co-son-tay | `200` | `Thành cổ Sơn Tây - Hà Nội \| Deep Culture` | `Son Tay Ancient Citadel - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1822` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/van-mieu-quoc-tu-giam | `200` | `Văn miếu Quốc Tử Giám - Hà Nội \| Deep Culture` | `Temple of Literature – Imperial Academy - Hanoi \| Deep Cult…` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1070` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-am-dien-quang-tu | `200` | `Chùa Am - Diên Quang Tự - Hà Tĩnh \| Deep Culture` | `Am Pagoda - Dien Quang Tu - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1428` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-cam-son | `200` | `Chùa Cảm Sơn - Hà Tĩnh \| Deep Culture` | `Cảm Sơn Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Cảm Sơn Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-con-son | `200` | `Chùa Côn Sơn - Hà Tĩnh \| Deep Culture` | `Côn Sơn Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Côn Sơn Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-da-thach-dong-tu | `200` | `Chùa Đá (Thạch Động Tự) - Hà Tĩnh \| Deep Culture` | `Stone Pagoda (Thach Dong Tu) - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Đại Hùng Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-dai-hung | `200` | `Chùa Đại Hùng - Hà Tĩnh \| Deep Culture` | `Đại Hùng Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Đại Hùng Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-giai-lam | `200` | `Chùa Giai Lam - Hà Tĩnh \| Deep Culture` | `Giai Lam Pagoda - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Cảm Sơn Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-hang | `200` | `Chùa Hang - Hà Tĩnh \| Deep Culture` | `Hang Pagoda - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1600` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-kim-lien | `200` | `Chùa Kim Liên - Hà Tĩnh \| Deep Culture` | `Kim Liên Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Kim Liên Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-kim-quang | `200` | `Chùa Kim Quang - Hà Tĩnh \| Deep Culture` | `Kim Quang Pagoda - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Lộc Hà Commune, Hà Tĩnh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-pho-do | `200` | `Chùa Phổ Độ - Hà Tĩnh \| Deep Culture` | `Phổ Độ Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Phổ Độ Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-phong-phan | `200` | `Chùa Phong Phạn - Hà Tĩnh \| Deep Culture` | `Phong Phạn Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Phong Phạn Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | `200` | `Chùa Quả - Hồ Nam Quốc Thái Tự - Hà Tĩnh \| Deep Culture` | `Quả Pagoda - Hồ Nam Quốc Thái Tự - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Quả Pagoda - Hồ Nam Quốc Thái Tự - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-luong | `200` | `Chùa Thanh Lương - Hà Tĩnh \| Deep Culture` | `Thanh Lương Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Thanh Lương Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-quang | `200` | `Chùa Thanh Quang - Hà Tĩnh \| Deep Culture` | `Thanh Quang Pagoda - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Cảm Sơn Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-tien-lu | `200` | `Chùa Tiên Lữ - Hà Tĩnh \| Deep Culture` | `Tien Lu Pagoda - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Côn Sơn Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-trieu-son | `200` | `Chùa Triệu Sơn - Hà Tĩnh \| Deep Culture` | `Triệu Sơn Pagoda - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Triệu Sơn Pagoda - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | `200` | `Đền Cả - Dinh Đô Quan Hoàng Mười - Hà Tĩnh \| Deep Culture` | `Cả Temple - Quan Hoàng Mười Residence - Ha Tinh \| Deep Cult…` | Title VN: Có; Text VN lọt (18 đoạn): `Cả Temple - Quan Hoàng Mười Residence - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-cho-cui | `200` | `Đền Chợ Củi - Hà Tĩnh \| Deep Culture` | `Cho Cui Temple - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1600` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/khu-di-tich-dai-thi-hao-nguyen-du | `200` | `Khu di tích Đại thi hào Nguyễn Du - Hà Tĩnh \| Deep Culture` | `Nguyen Du Memorial Site - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1965` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/khu-di-tich-tong-bi-thu-ha-huy-tap | `200` | `Khu di tích Tổng bí thư Hà Huy Tập - Hà Tĩnh \| Deep Culture` | `Hà Huy Tập General Secretary Memorial Site - Ha Tinh \| Deep…` | Title VN: Có; Text VN lọt (16 đoạn): `Hà Huy Tập General Secretary Memorial Site - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/nga-ba-dong-loc | `200` | `Ngã ba Đồng Lộc - Hà Tĩnh \| Deep Culture` | `Dong Loc Junction - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1968` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/bao-tang-hai-phong | `200` | `Bảo tàng Hải Phòng - Hải Phòng \| Deep Culture` | `Hai Phong Museum - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1919` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-do | `200` | `Chùa Đỏ - Hải Phòng \| Deep Culture` | `Đỏ Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Đỏ Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-du-hang | `200` | `Chùa Dư Hàng - Hải Phòng \| Deep Culture` | `Dư Hàng Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Dư Hàng Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hai-ninh | `200` | `Chùa Hải Ninh - Hải Phòng \| Deep Culture` | `Hải Ninh Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Hải Ninh Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hang | `200` | `Chùa Hang - Hải Phòng \| Deep Culture` | `Hang Pagoda - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Khu 1, Đồ Sơn Ward, Hải Phòng City` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hung-khanh | `200` | `Chùa Hưng Khánh - Hải Phòng \| Deep Culture` | `Hung Khanh Pagoda - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Thời Lý – Trần` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-nam-hai | `200` | `Chùa Nam Hải - Hải Phòng \| Deep Culture` | `Nam Hai Pagoda - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1954, thế kỷ XX` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-nhan-trai | `200` | `Chùa Nhân Trai - Hải Phòng \| Deep Culture` | `Nhan Trai Pagoda - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1541` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-pho-chieu | `200` | `Chùa Phổ Chiếu - Hải Phòng \| Deep Culture` | `Phổ Chiếu Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Phổ Chiếu Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-vinh-dinh | `200` | `Chùa Vĩnh Đình - Hải Phòng \| Deep Culture` | `Vĩnh Đình Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Vĩnh Đình Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-ba-de | `200` | `Đền Bà Đế - Hải Phòng \| Deep Culture` | `Ba De Temple - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thế kỷ XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-chua-mo | `200` | `Đền Chùa Mõ - Hải Phòng \| Deep Culture` | `Mõ Temple and Pagoda - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Mõ Temple and Pagoda - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/dinh-hang-kenh | `200` | `Đình Hàng Kênh - Hải Phòng \| Deep Culture` | `Hang Kenh Communal House - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1719` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/dinh-thu-vua-bao-dai | `200` | `Dinh Thự Vua Bảo Đại - Hải Phòng \| Deep Culture` | `Bao Dai King's Villa - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1928` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | `200` | `Khu tưởng niệm các Vua nhà Mạc - Hải Phòng \| Deep Culture` | `Mac Dynasty Kings Memorial Site - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Nhân Trai Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | `200` | `Nhà thờ Chính tòa Hải Phòng - Hải Phòng \| Deep Culture` | `Hai Phong Cathedral - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Đầu những năm 20 của thế kỷ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/thap-tuong-long | `200` | `Tháp Tường Long - Hải Phòng \| Deep Culture` | `Tuong Long Tower - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1059, do vua Lý Thánh Tông cho khởi dựng tháp` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/tu-duong-ho-mac | `200` | `Từ đường họ Mạc - Hải Phòng \| Deep Culture` | `Mac Family Ancestral Temple - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1905` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/tu-luong-xam | `200` | `Từ Lương Xâm - Hải Phòng \| Deep Culture` | `Tu Luong Xam - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Thời Lê Trung Hưng (Thế kỷ XVII)` |
| https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/van-mieu-mao-dien | `200` | `Văn miếu Mao Điền - Hải Phòng \| Deep Culture` | `Mao Dien Temple of Literature - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1740 đến 1800 dưới thời nhà Lê và Tây Sơn` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | `200` | `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Toà…` | `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Nat…` | Title VN: Có; Text VN lọt (27 đoạn): `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | `200` | `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài -…` | `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài -…` | Title VN: Có; Text VN lọt (17 đoạn): `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | `200` | `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phú Thọ…` | `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phu Tho…` | Title VN: Có; Text VN lọt (19 đoạn): `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | `200` | `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của…` | `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của…` | Title VN: Có; Text VN lọt (17 đoạn): `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của người Tày, Nùng, Thái - Natio…` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | `200` | `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Toàn …` | `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Natio…` | Title VN: Có; Text VN lọt (20 đoạn): `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | `200` | `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc…` | `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc…` | Title VN: Có; Text VN lọt (25 đoạn): `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | `200` | `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng t…` | `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng t…` | Title VN: Có; Text VN lọt (2 đoạn): `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng thờ Hùng Vương - Phu Tho \| Dee…` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | `200` | `Bảo tàng Chứng tích Chiến tranh - Hồ Chí Minh \| Deep Cultur…` | `War Remnants Museum - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1975` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Lịch sử Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep…` | `Ho Chi Minh City Museum of History - Ho Chi Minh City \| Dee…` | Title VN: Không; Text VN lọt (1 đoạn): `Năm 1929` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh - Hồ Chí Minh \| Dee…` | `Ho Chi Minh City Museum of Fine Arts - Ho Chi Minh City \| D…` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1987` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-phu-nu-nam-bo | `200` | `Bảo tàng Phụ nữ Nam Bộ - Hồ Chí Minh \| Deep Culture` | `Southern Women's Museum - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1985` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep Culture` | `Ho Chi Minh City Museum - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1978` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-buu-long | `200` | `Chùa Bửu Long - Hồ Chí Minh \| Deep Culture` | `Buu Long Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1942` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-chantarangsay | `200` | `Chùa Chantarangsay - Hồ Chí Minh \| Deep Culture` | `Chantarangsay Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1946` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-dieu-phap | `200` | `Chùa Diệu Pháp - Hồ Chí Minh \| Deep Culture` | `Dieu Phap Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-giac-lam | `200` | `Chùa Giác Lâm - Hồ Chí Minh \| Deep Culture` | `Giac Lam Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1744` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-hue-nghiem | `200` | `Chùa Huệ Nghiêm - Hồ Chí Minh \| Deep Culture` | `Hue Nghiem Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-ngoc-hoang | `200` | `Chùa Ngọc Hoàng - Hồ Chí Minh \| Deep Culture` | `Ngoc Hoang Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Đầu thế kỷ XX` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-phap-hoa | `200` | `Chùa Pháp Hoa - Hồ Chí Minh \| Deep Culture` | `Phap Hoa Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1928` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-vinh-nghiem | `200` | `Chùa Vĩnh Nghiêm - Hồ Chí Minh \| Deep Culture` | `Vinh Nghiem Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/chua-xa-loi | `200` | `Chùa Xá Lợi - Hồ Chí Minh \| Deep Culture` | `Xa Loi Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1956` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | `200` | `Đền Tưởng niệm Liệt sĩ Bến Dược - Hồ Chí Minh \| Deep Cultur…` | `Ben Duoc Martyrs Memorial Temple - Ho Chi Minh City \| Deep …` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1993` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/dinh-doc-lap | `200` | `Dinh Độc Lập - Hồ Chí Minh \| Deep Culture` | `Independence Palace - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1962` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | `200` | `Khu di tích lịch sử Địa đạo Củ Chi - Hồ Chí Minh \| Deep Cul…` | `Cu Chi Tunnels Historical Relic Site - Ho Chi Minh City \| D…` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1948` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/lang-ong-ba-chieu | `200` | `Lăng Ông Bà Chiểu - Hồ Chí Minh \| Deep Culture` | `Tomb of Le Van Duyet (Lang Ong Ba Chieu) - Ho Chi Minh City …` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1832` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | `200` | `Miếu Bà Thiên Hậu - Hội quán Tuệ Thành - Hồ Chí Minh \| Deep…` | `Thien Hau Temple - Tue Thanh Assembly Hall - Ho Chi Minh Cit…` | Title VN: Không; Text VN lọt (3 đoạn): `Việt Nam Quốc Tự` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/nam-thien-nhat-tru | `200` | `Nam Thiên Nhất Trụ - Hồ Chí Minh \| Deep Culture` | `Nam Thien Nhat Tru Pagoda - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `100 Đặng Văn Bi, Thủ Đức Ward, Ho Chi Minh City` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | `200` | `Nhà thờ Vĩnh Hội - Hồ Chí Minh \| Deep Culture` | `Vinh Hoi Church - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1875` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/phap-vien-minh-dang-quang | `200` | `Pháp viện Minh Đăng Quang - Hồ Chí Minh \| Deep Culture` | `Minh Dang Quang Dharma Institute - Ho Chi Minh City \| Deep …` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 1968` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/to-dinh-buu-thanh | `200` | `Tổ đình Bửu Thạnh - Hồ Chí Minh \| Deep Culture` | `Buu Thanh Ancestral Temple - Ho Chi Minh City \| Deep Cultur…` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1801` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/tu-vien-khanh-an | `200` | `Tu viện Khánh An - Hồ Chí Minh \| Deep Culture` | `Khanh An Monastery - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1905` |
| https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/viet-nam-quoc-tu | `200` | `Việt Nam Quốc Tự - Hồ Chí Minh \| Deep Culture` | `Vietnam Quoc Tu - Ho Chi Minh City \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | `200` | `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống …` | `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống …` | Title VN: Có; Text VN lọt (17 đoạn): `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | `200` | `Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng …` | `Phat Tich Pagoda's Peony Viewing Festival – An Elegant Sprin…` | Title VN: Không; Text VN lọt (12 đoạn): `The Khán hoa mẫu đơn Festival at Phật Tích Pagoda - an elegant spring tradition of the Kin…` |
| https://v3-deepculture.vercel.app/en/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | `200` | `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt -…` | `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt -…` | Title VN: Có; Text VN lọt (16 đoạn): `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | `200` | `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bắc N…` | `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bac N…` | Title VN: Có; Text VN lọt (23 đoạn): `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/bao-tang-co-vat-cung-dinh | `200` | `Bảo tàng Cổ vật Cung đình - Huế \| Deep Culture` | `Museum of Royal Antiquities - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `No. 3 Lê Trực Street, Phú Xuân Ward, Huế City` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-giac-luong | `200` | `Chùa Giác Lương - Huế \| Deep Culture` | `Giác Lương Pagoda - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Giác Lương Pagoda - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-huyen-khong-son-thuong | `200` | `Chùa Huyền Không Sơn Thượng - Huế \| Deep Culture` | `Huyen Khong Son Thuong Pagoda - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1989` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-thien-mu | `200` | `Chùa Thiên Mụ - Huế \| Deep Culture` | `Thiên Mụ Pagoda - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Thiên Mụ Pagoda - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/cung-an-dinh | `200` | `Cung An Định - Huế \| Deep Culture` | `An Dinh Palace - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1902` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | `200` | `Đại nội Huế (Ngọ môn, Kỳ đài, Điện Thái Hòa, Đại Cung Môn, C…` | `Hue Imperial City (Meridian Gate, Flag Tower, Thai Hoa Palac…` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1804` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/dien-hon-chen | `200` | `Điện Hòn Chén - Huế \| Deep Culture` | `Hòn Chén Temple - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Hòn Chén Temple - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/khu-di-tich-lich-su-chin-ham | `200` | `Khu di tích lịch sử Chín Hầm - Huế \| Deep Culture` | `Chin Ham Historical Relic Site - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1941` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-co-phuoc-tich | `200` | `Làng cổ Phước Tích - Huế \| Deep Culture` | `Phước Tích Ancient Village - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Phước Tích Ancient Village - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-dan-lat-bao-la | `200` | `Làng đan lát Bao La - Huế \| Deep Culture` | `Bao La Weaving Village - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Bao La Hamlet – Đức Nhuận, Đan Điền Commune, Hue City` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-duc-duc | `200` | `Lăng Dục Đức - Huế \| Deep Culture` | `Dục Đức Tomb - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Dục Đức Tomb - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-gia-long | `200` | `Lăng Gia Long - Huế \| Deep Culture` | `Gia Long Tomb - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (23 đoạn): `Thiên Thọ Sơn area, Định Môn village, Kim Long ward, Huế city` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-hoa-giay-thanh-tien | `200` | `Làng hoa giấy Thanh Tiên - Huế \| Deep Culture` | `Thanh Tien Paper Flower Village - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Hơn 300 năm` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-huong-thuy-xuan | `200` | `Làng hương Thủy Xuân - Huế \| Deep Culture` | `Thủy Xuân Incense Village - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Thủy Xuân Incense Village - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-khai-dinh | `200` | `Lăng Khải Định - Huế \| Deep Culture` | `Khai Dinh Tomb - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1920` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-minh-mang | `200` | `Lăng Minh Mạng - Huế \| Deep Culture` | `Minh Mang Tomb - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1840` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-sinh | `200` | `Làng Sình - Huế \| Deep Culture` | `Sình Village - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Sình Village - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-tu-duc | `200` | `Lăng Tự Đức - Huế \| Deep Culture` | `Tự Đức Tomb - Hue \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Tự Đức Tomb - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | `200` | `Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đư…` | `Memorial House of President Ho Chi Minh's Childhood on Mai T…` | Title VN: Không; Text VN lọt (7 đoạn): `Cuối thế kỷ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/hue/truong-quoc-hoc-hue | `200` | `Trường Quốc học Huế - Huế \| Deep Culture` | `Hue National High School - Hue \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1896` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-chuong | `200` | `Chùa Chuông - Hưng Yên \| Deep Culture` | `Chuong Pagoda - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Thế kỉ XV thời Hậu Lê*` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-huong-lang | `200` | `Chùa Hương Lãng - Hưng Yên \| Deep Culture` | `Hương Lãng Pagoda - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (12 đoạn): `Hương Lãng Pagoda - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-keo-thai-binh | `200` | `Chùa Keo (Thái Bình) - Hưng Yên \| Deep Culture` | `Keo Pagoda (Thai Binh) - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1630` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-nom | `200` | `Chùa Nôm - Hưng Yên \| Deep Culture` | `Nom Pagoda - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng thế kỉ 17` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | `200` | `Chùa Thái Lạc (Chùa Pháp Vân) - Hưng Yên \| Deep Culture` | `Thai Lac Pagoda (Phap Van Pagoda) - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Khởi dựng từ thời Trần (1225 - 1400)` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-a-sao | `200` | `Đền A Sào - Hưng Yên \| Deep Culture` | `A Sào Temple - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `A Sào Temple - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-an-xa-den-dau-an | `200` | `Đền An Xá (Đền Đậu An) - Hưng Yên \| Deep Culture` | `An Xa Temple (Dau An Temple) - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Khoảng thế kỷ XVI–XVII` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-da-trach-den-hoa | `200` | `Đền Dạ Trạch (Đền Hóa) - Hưng Yên \| Deep Culture` | `Da Trach Temple (Hoa Temple) - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Niên đại khởi dựng chưa xác định; kiến trúc hiện nay chủ yếu được hình thành qua đợt trùng…` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-dong-bang | `200` | `Đền Đồng Bằng - Hưng Yên \| Deep Culture` | `Dong Bang Temple - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Thời Hùng Vương thứ 18` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-het | `200` | `Đền Hét - Hưng Yên \| Deep Culture` | `Hét Temple - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Hét Temple - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-mau | `200` | `Đền Mẫu - Hưng Yên \| Deep Culture` | `Mother Temple - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1279` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-phu-ung | `200` | `Đền Phù Ủng - Hưng Yên \| Deep Culture` | `Phù Ủng Temple - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Phù Ủng Temple - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-thien-hau | `200` | `Đền Thiên Hậu - Hưng Yên \| Deep Culture` | `Thien Hau Temple - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1640` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/den-tien-la | `200` | `Đền Tiên La - Hưng Yên \| Deep Culture` | `Tien La Temple - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng Năm 43 SCN` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/dinh-nom | `200` | `Đình Nôm - Hưng Yên \| Deep Culture` | `Nom Communal House - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng thế kỉ 17` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/ho-ban-nguyet | `200` | `Hồ Bán Nguyệt - Hưng Yên \| Deep Culture` | `Bán Nguyệt Lake - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (10 đoạn): `Bán Nguyệt Lake - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | `200` | `Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm - Hưng Yên \| De…` | `Dong Xam Silver Engraving Craft Village and Dong Xam Temple …` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1428` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | `200` | `Nhà tưởng niệm Tổng Bí thư Nguyễn Văn Linh - Hưng Yên \| Dee…` | `Memorial House of General Secretary Nguyen Van Linh - Hung Y…` | Title VN: Không; Text VN lọt (4 đoạn): `Thái Lạc (Chua Phap Van) Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | `200` | `Quần thể Đình – Đền – Chùa Bình Cách - Hưng Yên \| Deep Cult…` | `Binh Cach Communal House – Temple – Pagoda Complex - Hung Ye…` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng dựng từ thời Trần (Thế kỷ XIII-XIV)` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/van-mieu-xich-dang | `200` | `Văn miếu Xích Đằng - Hưng Yên \| Deep Culture` | `Xich Dang Temple of Literature - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1071` |
| https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/xa-nghia-tru | `200` | `Xã Nghĩa Trụ - Hưng Yên \| Deep Culture` | `Nghia Tru Commune - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Thái Lạc (Chua Phap Van) Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-gia-khau-1 | `200` | `Bản Gia Khâu 1 - Lai Châu \| Deep Culture` | `Ban Gia Khau 1 - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1999` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-hon | `200` | `Bản Hon - Lai Châu \| Deep Culture` | `Ban Hon - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Nhiều thế kỷ trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-lao-chai-1 | `200` | `Bản Lao Chải 1 - Lai Châu \| Deep Culture` | `Lao Chai 1 Village - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Thời Pháp thuộc (năm 1900)` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-lao-ty-phung | `200` | `Bản Lao Tỷ Phùng - Lai Châu \| Deep Culture` | `Lao Ty Phung Village - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Nhiều thế kỷ trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-san-thang | `200` | `Bản San Thàng - Lai Châu \| Deep Culture` | `San Thang Village - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Hàng trăm năm trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-tham | `200` | `Bản Thẳm - Lai Châu \| Deep Culture` | `Ban Tham - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Nhiều thế kỷ trước` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/ban-then | `200` | `Bản Thèn - Lai Châu \| Deep Culture` | `Thèn Village - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Thèn Village - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/bao-tang-tinh-lai-chau | `200` | `Bảo tàng tỉnh Lai Châu - Lai Châu \| Deep Culture` | `Lai Chau Provincial Museum - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2004` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/cau-kinh | `200` | `Cầu Kính - Lai Châu \| Deep Culture` | `Glass Bridge - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 2017` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/chua-linh-son | `200` | `Chùa Linh Sơn - Lai Châu \| Deep Culture` | `Linh Son Pagoda - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2019` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/chua-linh-ung-lai-chau | `200` | `Chùa Linh Ứng Lai Châu - Lai Châu \| Deep Culture` | `Linh Ung Lai Chau Pagoda - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2018` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/den-quan-hoang-bay | `200` | `Đền Quan Hoàng Bảy - Lai Châu \| Deep Culture` | `Quan Hoang Bay Temple - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2017` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/den-tho-vua-le-loi | `200` | `Đền thờ Vua Lê Lợi - Lai Châu \| Deep Culture` | `King Lê Lợi Temple - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `King Lê Lợi Temple - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/dong-thien-duong | `200` | `Động Thiên Đường - Lai Châu \| Deep Culture` | `Thien Duong Cave - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2006` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/dong-thien-mon | `200` | `Động Thiên Môn - Lai Châu \| Deep Culture` | `Thien Mon Cave - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2006` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/dong-tien-son | `200` | `Động Tiên Sơn - Lai Châu \| Deep Culture` | `Tien Son Cave - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1986` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | `200` | `Người Cống - Những dấu ấn văn hóa nơi biên viễn Tây Bắc - La…` | `Người Cống - Những dấu ấn văn hóa nơi biên viễn Tây Bắc - La…` | Title VN: Có; Text VN lọt (24 đoạn): `Người Cống - Những dấu ấn văn hóa nơi biên viễn Tây Bắc - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/o-quy-ho-tu | `200` | `Ô Quy Hồ Tự - Lai Châu \| Deep Culture` | `O Quy Ho Pagoda - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Ô Quy Hồ Heaven's Gate Tourist Area, Bình Lư Commune, Lai Châu Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/si-thau-chai | `200` | `Sì Thâu Chải - Lai Châu \| Deep Culture` | `Si Thau Chai Village - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Tả Lèng Commune, Lai Châu Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | `200` | `Suối Vàng - Thác Tình Yêu - Lai Châu \| Deep Culture` | `Golden Stream - Love Waterfall - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Trạm Tôn – Núi Xẻ area, Sa Pa ward, Lào Cai province` |
| https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/tuong-dai-bac-ho-voi-cac-dan-toc-tinh-lai-chau | `200` | `Tượng đài Bác Hồ với các dân tộc tỉnh Lai Châu - Lai Châu \|…` | `Monument of Uncle Ho with the Ethnic Groups of Lai Chau Prov…` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2009` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/bao-tang-lam-dong | `200` | `Bảo tàng Lâm Đồng - Lâm Đồng \| Deep Culture` | `Lam Dong Museum - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Cung Nam Phương Hoàng Hậu` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/cho-da-lat | `200` | `Chợ Đà Lạt - Lâm Đồng \| Deep Culture` | `Da Lat Market - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1929` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chu-ru-sac-mau-van-hoa-o-giua-dai-ngan-tay-nguyen | `200` | `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lâm Đồ…` | `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lam Do…` | Title VN: Có; Text VN lọt (19 đoạn): `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-linh-phuoc | `200` | `Chùa Linh Phước - Lâm Đồng \| Deep Culture` | `Linh Phước Pagoda - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Linh Phước Pagoda - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-linh-son | `200` | `Chùa Linh Sơn - Lâm Đồng \| Deep Culture` | `Linh Son Pagoda - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1940` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/chua-tu-quang | `200` | `Chùa Từ Quang - Lâm Đồng \| Deep Culture` | `Tu Quang Pagoda - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Chưa xác minh` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | `200` | `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - L…` | `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - L…` | Title VN: Có; Text VN lọt (59 đoạn): `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | `200` | `Cung Nam Phương Hoàng Hậu - Lâm Đồng \| Deep Culture` | `Palace of Queen Nam Phuong - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1934` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | `200` | `Điểm tham quan Hồng treo gió Gia Thịnh Farm - Lâm Đồng \| De…` | `Gia Thinh Farm Wind-Dried Persimmon Tourist Site - Lam Dong …` | Title VN: Không; Text VN lọt (4 đoạn): `Chưa xác minh` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/dinh-i-bao-dai | `200` | `Dinh I Bảo Đại - Lâm Đồng \| Deep Culture` | `Bao Dai Palace I - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Số 01 Trần Quang Diệu, phường Xuân Hương - Đà Lạt, tỉnh Lâm Đồng` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/dinh-iii-bao-dai | `200` | `Dinh III Bảo Đại - Lâm Đồng \| Deep Culture` | `Bao Dai Palace III - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1933` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/ga-da-lat | `200` | `Ga Đà Lạt - Lâm Đồng \| Deep Culture` | `Da Lat Railway Station - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1938` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/ho-xuan-huong | `200` | `Hồ Xuân Hương - Lâm Đồng \| Deep Culture` | `Xuân Hương Lake - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Xuân Hương Lake - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/lang-hoa-van-thanh | `200` | `Làng hoa Vạn Thành - Lâm Đồng \| Deep Culture` | `Van Thanh Flower Village - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Khoảng 1955–1956` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-chanh-toa-giao-phan-da-lat | `200` | `Nhà Thờ Chánh Tòa Giáo Phận Đà Lạt - Lâm Đồng \| Deep Cultur…` | `Da Lat Diocese Cathedral - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Dinh III Bảo Đại` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | `200` | `Nhà thờ Giáo xứ Đa Lộc - Lâm Đồng \| Deep Culture` | `Da Loc Parish Church - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Thánh thất Đa Phước` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | `200` | `Nhà thờ Giáo xứ Thánh Mẫu Đà Lạt - Lâm Đồng \| Deep Culture` | `Da Lat Holy Mother Parish Church - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | `200` | `Nhà Thờ Giáo Xứ Thiện Lâm - Lâm Đồng \| Deep Culture` | `Thien Lam Parish Church - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Trường Cao đẳng Đà Lạt` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-mai-anh | `200` | `Nhà thờ Mai Anh - Lâm Đồng \| Deep Culture` | `Mai Anh Church - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1943` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/thanh-that-da-phuoc | `200` | `Thánh thất Đa Phước - Lâm Đồng \| Deep Culture` | `Da Phuoc Holy Temple - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1938` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/thung-lung-tinh-yeu | `200` | `Thung Lũng Tình Yêu - Lâm Đồng \| Deep Culture` | `Valley of Love - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `No. 03–05–07 Mai Anh Đào, Lâm Viên Ward - Đà Lạt, Lâm Đồng Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/trung-tam-luu-tru-quoc-gia-iv | `200` | `Trung tâm Lưu trữ Quốc gia IV - Lâm Đồng \| Deep Culture` | `National Archives Center No.4 - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Đà Lạt Market` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/truong-cao-dang-da-lat | `200` | `Trường Cao đẳng Đà Lạt - Lâm Đồng \| Deep Culture` | `Da Lat College - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1927` |
| https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/vien-nghien-cuu-khoa-hoc-tay-nguyen | `200` | `Viện Nghiên cứu Khoa học Tây Nguyên - Lâm Đồng \| Deep Cultu…` | `Tay Nguyen Institute for Scientific Research - Lam Dong \| D…` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1978` |
| https://v3-deepculture.vercel.app/en/van-hoa/lang-son/ssac-cham-noi-bien-vien-nguoc-dong-kham-pha-dan-toc-nung | `200` | `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc …` | `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc …` | Title VN: Có; Text VN lọt (4 đoạn): `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc Nùng - Lang Son \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/ban-cat-cat | `200` | `Bản Cát Cát - Lào Cai \| Deep Culture` | `Cat Cat Village - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Giữa thế kỷ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/bao-an-thien-tu | `200` | `Bảo An Thiền Tự - Lào Cai \| Deep Culture` | `Bảo An Zen Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Bảo An Zen Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/bao-tang-tinh-lao-cai | `200` | `Bảo tàng tỉnh Lào Cai - Lào Cai \| Deep Culture` | `Lao Cai Provincial Museum - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2016` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/bao-tang-yen-bai | `200` | `Bảo tàng Yên Bái - Lào Cai \| Deep Culture` | `Yen Bai Museum - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 2020` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/chua-cam-lo-den-doi-co | `200` | `Chùa Cam Lộ & Đền Đôi Cô - Lào Cai \| Deep Culture` | `Cam Lộ Pagoda & Đôi Cô Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Cam Lộ Pagoda & Đôi Cô Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/chua-tan-bao | `200` | `Chùa Tân Bảo - Lào Cai \| Deep Culture` | `Tan Bao Pagoda - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Trần` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/chua-tung-lam | `200` | `Chùa Tùng Lâm - Lào Cai \| Deep Culture` | `Tung Lam Pagoda - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Cuối triều Nguyễn (khoảng cuối thế kỷ XIX đến đầu thế kỷ XX)` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-bao-ha | `200` | `Đền Bảo Hà - Lào Cai \| Deep Culture` | `Bao Ha Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Cuối thời nhà Lê (niên hiệu Cảnh Hưng) (1740 -1786)` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-cam | `200` | `Đền Cấm - Lào Cai \| Deep Culture` | `Cấm Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Cấm Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-co-tan-an | `200` | `Đền Cô Tân An - Lào Cai \| Deep Culture` | `Cô Tân An Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Cô Tân An Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-co-tan-an-co | `200` | `Đền Cô Tân An Cổ - Lào Cai \| Deep Culture` | `Co Tan An Co Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1971` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-hang-pho | `200` | `Đền Hàng Phố - Lào Cai \| Deep Culture` | `Hang Pho Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Cuối thế kỳ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau | `200` | `Đền Mẫu - Lào Cai \| Deep Culture` | `Mẫu Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Mẫu Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau-son | `200` | `Đền Mẫu Sơn - Lào Cai \| Deep Culture` | `Mother Temple of the Mountain - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng năm 1807` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau-thuong | `200` | `Đền Mẫu Thượng - Lào Cai \| Deep Culture` | `Mẫu Thượng Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Mẫu Thượng Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-phuc-khanh | `200` | `Đền Phúc Khánh - Lào Cai \| Deep Culture` | `Phuc Khanh Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Cuối thế kỷ XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-quan | `200` | `Đền Quan - Lào Cai \| Deep Culture` | `Quan Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Lào Cai Ward, Lào Cai Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-thuong | `200` | `Đền Thượng - Lào Cai \| Deep Culture` | `Thượng Temple - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Thượng Temple - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-van-hoa | `200` | `Đền Vạn Hòa - Lào Cai \| Deep Culture` | `Van Hoa Temple - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1980` |
| https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/truc-lam-dai-giac | `200` | `Trúc Lâm Đại Giác - Lào Cai \| Deep Culture` | `Truc Lam Dai Giac - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2017` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | `200` | `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trư…` | `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trư…` | Title VN: Có; Text VN lọt (11 đoạn): `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ - …` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | `200` | `Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của…` | `Do Son Buffalo Fighting Festival - A Symbol of the Martial S…` | Title VN: Không; Text VN lọt (9 đoạn): `Đồ Sơn buffalo fighting festival - a symbol of the martial spirit of Hải Phòng residents` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | `200` | `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông H…` | `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông H…` | Title VN: Có; Text VN lọt (21 đoạn): `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | `200` | `Lễ hội Cổ Loa-dấu ấn lịch sử và tín ngưỡng trên đất Kinh đô …` | `Co Loa Festival - A Historical and Spiritual Imprint on the …` | Title VN: Không; Text VN lọt (13 đoạn): `Cổ Loa Festival - A Historical and Spiritual Imprint on the Land of the Âu Lạc Capital` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | `200` | `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoà…` | `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoà…` | Title VN: Có; Text VN lọt (12 đoạn): `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | `200` | `Lễ hội đền Suối Mỡ-khúc tri ân vị thánh mẫu mở mạch nguồn số…` | `Suoi Mo Temple Festival – A Tribute to the Holy Mother Who O…` | Title VN: Không; Text VN lọt (14 đoạn): `Suối Mỡ Temple Festival – A Tribute to the Holy Mother Who Opened the Source of Life` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | `200` | `Lễ hội đền Tiên La-hồn thiêng nữ tướng vùng Đông Bắc Bộ - Hư…` | `Tien La Temple Festival – The Sacred Soul of the Female Gene…` | Title VN: Không; Text VN lọt (13 đoạn): `Tiên La Temple Festival - the sacred soul of a female general in the Northern Delta region` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | `200` | `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn…` | `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn…` | Title VN: Có; Text VN lọt (12 đoạn): `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc - Dien Bien \| De…` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | `200` | `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ…` | `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ…` | Title VN: Có; Text VN lọt (6 đoạn): `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ - Khi cả dòng sông hò reo - N…` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | `200` | `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường tron…` | `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường tron…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường trong ngày hội cơm mới - Phu Tho \…` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | `200` | `Lễ hội Sòng Sơn - Ba Dội: dấu ấn tín ngường và lịch sử xứ Th…` | `Sòng Sơn-Ba Dội Festival: Imprint of Belief and History of T…` | Title VN: Có; Text VN lọt (2 đoạn): `Sòng Sơn-Ba Dội Festival: Imprint of Belief and History of Thanh Land - Thanh Hoa \| Deep …` |
| https://v3-deepculture.vercel.app/en/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | `200` | `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín n…` | `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín n…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín ngưỡng cầu mùa - Bac Ninh \| De…` |
| https://v3-deepculture.vercel.app/en/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | `200` | `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Toàn quố…` | `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Nationwi…` | Title VN: Có; Text VN lọt (14 đoạn): `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | `200` | `Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa - An Giang \…` | `Tan Chau Silk - the glossy black from the mặc nưa fruit - An…` | Title VN: Có; Text VN lọt (2 đoạn): `Tan Chau Silk - the glossy black from the mặc nưa fruit - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | `200` | `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở …` | `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở …` | Title VN: Có; Text VN lọt (15 đoạn): `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở Quỳnh Nhai, Sơn La - Son La \|…` |
| https://v3-deepculture.vercel.app/en/van-hoa/mam-com-tet-mien-bac-huong-vi-cua-nep-nha-va-ngay-doan-vien | `200` | `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên…` | `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên…` | Title VN: Có; Text VN lọt (29 đoạn): `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên - Bac Ninh, Cao Bang +10 \| D…` |
| https://v3-deepculture.vercel.app/en/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | `200` | `Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài - H…` | `Phu Vinh Bamboo and Rattan Weaving - The Essence of Silk Han…` | Title VN: Không; Text VN lọt (4 đoạn): `Phu Vinh Bamboo and Rattan Weaving - The Essence of the "Silk Hands" of the Xứ Đoài Region` |
| https://v3-deepculture.vercel.app/en/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | `200` | `Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Đà Nẵng \| Dee…` | `MÌ QUẢNG - HỒN ĐẤT XỨ QUẢNG TRÊN SỢI MÌ GẠO - Da Nang \| Dee…` | Title VN: Có; Text VN lọt (16 đoạn): `MÌ QUẢNG - HỒN ĐẤT XỨ QUẢNG TRÊN SỢI MÌ GẠO - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/mua-roi-viet-nam-nghe-thuat-ke-chuyen-bang-nhung-con-roi | `200` | `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - …` | `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - …` | Title VN: Có; Text VN lọt (26 đoạn): `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | `200` | `Nem chua Thanh Hóa – vị chua cay gói trong lá xanh - Thanh H…` | `Thanh Hoa Fermented Pork Roll – Spicy and Sour Flavor Wrappe…` | Title VN: Không; Text VN lọt (12 đoạn): `Thanh Hóa Fermented Pork Roll – A Spicy and Sour Flavor Wrapped in Green Leaves` |
| https://v3-deepculture.vercel.app/en/van-hoa/net-dep-van-hoa-dan-toc-la-hu-sac-mau-khan-len-giua-dai-ngan-tay-bac | `200` | `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NG…` | `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NG…` | Title VN: Có; Text VN lọt (38 đoạn): `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NGÀN TÂY BẮC - Lai Chau \| Deep …` |
| https://v3-deepculture.vercel.app/en/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | `200` | `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Toàn q…` | `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Nation…` | Title VN: Có; Text VN lọt (5 đoạn): `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/bao-tang-nghe-an | `200` | `Bảo tàng Nghệ An - Nghệ An \| Deep Culture` | `Nghe An Museum - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1979` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-can-linh | `200` | `Chùa Cần Linh - Nghệ An \| Deep Culture` | `Cần Linh Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Cần Linh Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-dai-tue | `200` | `Chùa Đại Tuệ - Nghệ An \| Deep Culture` | `Đại Tuệ Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Đại Tuệ Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-diec | `200` | `Chùa Diệc - Nghệ An \| Deep Culture` | `Diệc Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Diệc Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-duc-hau | `200` | `Chùa Đức Hậu - Nghệ An \| Deep Culture` | `Đức Hậu Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Đức Hậu Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-ha | `200` | `Chùa Hà - Nghệ An \| Deep Culture` | `Hà Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (31 đoạn): `Hà Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-hung-khanh | `200` | `Chùa Hưng Khánh - Nghệ An \| Deep Culture` | `Hung Khanh Pagoda - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Khởi dựng vào năm Đinh Hợi (khoảng trước thế kỷ XVI – XVII)` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-lam-son | `200` | `Chùa Lam Sơn - Nghệ An \| Deep Culture` | `Lam Son Pagoda - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1712 dưới thời vua Lê Dụ Tông` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-linh-son-nghe-an | `200` | `Chùa Linh Sơn Nghệ An - Nghệ An \| Deep Culture` | `Linh Son Pagoda Nghe An - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Thế kỷ XVIII` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-lo-son | `200` | `Chùa Lô Sơn - Nghệ An \| Deep Culture` | `Lô Sơn Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Lô Sơn Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-long-hai | `200` | `Chùa Long Hải - Nghệ An \| Deep Culture` | `Long Hải Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Long Hải Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-trang-an | `200` | `Chùa Tràng An - Nghệ An \| Deep Culture` | `Tràng An Pagoda - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Tràng An Pagoda - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-chung-son | `200` | `Đền Chung Sơn - Nghệ An \| Deep Culture` | `Chung Son Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Khởi công: 2012` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-con | `200` | `Đền Cờn - Nghệ An \| Deep Culture` | `Con Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Thế kỷ thứ XIII (Khoảng năm 1235)` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-cuong | `200` | `Đền Cuông - Nghệ An \| Deep Culture` | `Cuong Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Khoảng từ thời Hậu Lê` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-dien-co | `200` | `Đền Diên Cờ - Nghệ An \| Deep Culture` | `Dien Co Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Khởi dựng từ thời Lê Trung Hưng` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-hong-son | `200` | `Đền Hồng Sơn - Nghệ An \| Deep Culture` | `Hong Son Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1831 dưới triều vua Minh Mạng` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-ong-hoang-muoi | `200` | `Đền Ông Hoàng Mười - Nghệ An \| Deep Culture` | `Ong Hoang Muoi Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1634` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-tho-hong-hung-dat | `200` | `Đền thờ Hồng Hưng Dật - Nghệ An \| Deep Culture` | `Hồ Hưng Dật Temple - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (27 đoạn): `Hồ Hưng Dật Temple - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-tho-vua-quang-trung | `200` | `Đền thờ Vua Quang Trung - Nghệ An \| Deep Culture` | `King Quang Trung Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 2005` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-yen-due | `200` | `Đền Yên Duệ - Nghệ An \| Deep Culture` | `Yen Due Temple - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Từ thời Lê Trung Hưng` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/di-tich-luu-niem-phan-boi-chau | `200` | `Di tích lưu niệm Phan Bội Châu - Nghệ An \| Deep Culture` | `Phan Boi Chau Memorial Site - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1860` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/dong-yen-co-tu | `200` | `Đông Yên Cổ Tự - Nghệ An \| Deep Culture` | `Đông Yên Ancient Temple - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Đông Yên Ancient Temple - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/lang-sen-que-bac | `200` | `Làng Sen Quê Bác - Nghệ An \| Deep Culture` | `Sen Village, Uncle Ho's Homeland - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Vào khoảng thế kỷ XV – XVI (thời Hậu Lê)` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/nha-tuong-niem-le-hong-phong | `200` | `Nhà tưởng niệm Lê Hồng Phong - Nghệ An \| Deep Culture` | `Le Hong Phong Memorial House - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Đức Hậu Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | `200` | `Nghề đan đó Thủ Sỹ - Nét tinh xảo từ những nan tre vùng đồng…` | `Thủ Sỹ Fish Trap Weaving Craft - Exquisite Craftsmanship fro…` | Title VN: Có; Text VN lọt (2 đoạn): `Thủ Sỹ Fish Trap Weaving Craft - Exquisite Craftsmanship from Bamboo Splints of the Delta …` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | `200` | `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - …` | `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - …` | Title VN: Có; Text VN lọt (17 đoạn): `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | `200` | `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Toàn…` | `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Nati…` | Title VN: Có; Text VN lọt (23 đoạn): `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | `200` | `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn -…` | `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn -…` | Title VN: Có; Text VN lọt (19 đoạn): `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn - Hue \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-ba-danh | `200` | `Chùa Bà Đanh - Ninh Bình \| Deep Culture` | `Bà Đanh Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Bà Đanh Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bai-dinh | `200` | `Chùa Bái Đính - Ninh Bình \| Deep Culture` | `Bai Dinh Pagoda - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỷ XII` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bau | `200` | `Chùa Bầu - Ninh Bình \| Deep Culture` | `Bau Pagoda - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Phủ Lý Ward, Ninh Bình Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-bich-dong | `200` | `Chùa Bích Động - Ninh Bình \| Deep Culture` | `Bich Dong Pagoda - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1428` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-co-le | `200` | `Chùa Cổ Lễ - Ninh Bình \| Deep Culture` | `Cổ Lễ Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Cổ Lễ Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-de-tu | `200` | `Chùa Đệ Tứ - Ninh Bình \| Deep Culture` | `Đệ Tứ Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Đệ Tứ Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-keo-hanh-thien | `200` | `Chùa Keo Hành Thiện - Ninh Bình \| Deep Culture` | `Keo Hanh Thien Pagoda - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1061` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-long-doi-son | `200` | `Chùa Long Đọi Sơn - Ninh Bình \| Deep Culture` | `Long Đọi Sơn Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Long Đọi Sơn Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-luong | `200` | `Chùa Lương - Ninh Bình \| Deep Culture` | `Lương Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Lương Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-non-nuoc | `200` | `Chùa Non Nước - Ninh Bình \| Deep Culture` | `Non Nuoc Pagoda - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Lý Nhân Tông (1072–1127)` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-pho-minh | `200` | `Chùa Phổ Minh - Ninh Bình \| Deep Culture` | `Phổ Minh Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Phổ Minh Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-phuc-chi | `200` | `Chùa Phúc Chỉ - Ninh Bình \| Deep Culture` | `Phúc Chỉ Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Phúc Chỉ Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-tam-chuc | `200` | `Chùa Tam Chúc - Ninh Bình \| Deep Culture` | `Tam Chúc Pagoda - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Tam Chúc Pagoda - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-lanh-giang | `200` | `Đền Lảnh Giang - Ninh Bình \| Deep Culture` | `Lanh Giang Temple - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Chưa xác định niên đại khởi dựng; thần tích gắn với thời Hùng Vương` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-thai-vi | `200` | `Đền Thái Vi - Ninh Bình \| Deep Culture` | `Thai Vi Temple - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1258` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-tho-truong-han-sieu | `200` | `Đền Thờ Trương Hán Siêu - Ninh Bình \| Deep Culture` | `Truong Han Sieu Temple - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1998` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/den-tran-thuong | `200` | `Đền Trần Thương - Ninh Bình \| Deep Culture` | `Tran Thuong Temple - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời Hậu Lê` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/khu-di-tich-den-tran | `200` | `Khu di tích Đền Trần - Ninh Bình \| Deep Culture` | `Tran Temple Relic Site - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1694` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | `200` | `Khu di tích lịch sử và kiến trúc nghệ thuật Cố đô Hoa Lư - N…` | `Hoa Lu Ancient Capital Historical and Architectural Art Reli…` | Title VN: Không; Text VN lọt (4 đoạn): `Thế kỷ X` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/lang-lua-nha-xa | `200` | `Làng lụa Nha Xá - Ninh Bình \| Deep Culture` | `Nha Xa Silk Village - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Cuối thế kỷ XIII – đầu thế kỷ XIV` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | `200` | `Nhà lưu niệm cố Tổng bí thư Trường Chinh - Ninh Bình \| Deep…` | `Memorial House of the late General Secretary Truong Chinh - …` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1902` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/phu-giay | `200` | `Phủ Giầy - Ninh Bình \| Deep Culture` | `Phu Giay Temple Complex - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Vụ Bản Commune, Ninh Bình Province.` |
| https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | `200` | `Quần thể danh thắng Tràng An - Ninh Bình \| Deep Culture` | `Trang An Landscape Complex - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Chưa xác định thời điểm, UNESCO ghi danh Quần thể danh thắng Tràng An: 2014` |
| https://v3-deepculture.vercel.app/en/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | `200` | `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây …` | `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây …` | Title VN: Có; Text VN lọt (25 đoạn): `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc - Nationwide \| Deep Cultu…` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/bao-tang-hung-vuong | `200` | `Bảo tàng Hùng Vương - Phú Thọ \| Deep Culture` | `Hung Kings Museum - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Xây dựng năm 1987; khánh thành năm 1993` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-ha-tien | `200` | `Chùa Hà Tiên - Phú Thọ \| Deep Culture` | `Hà Tiên Pagoda - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Hà Tiên Pagoda - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-khanh | `200` | `Chùa Khánh - Phú Thọ \| Deep Culture` | `Khánh Pagoda - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Khánh Pagoda - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-tich-son | `200` | `Chùa Tích Sơn - Phú Thọ \| Deep Culture` | `Tich Son Pagoda - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Chưa xác định được niên đại tuyệt đối; căn cứ đặc điểm kiến trúc, điêu khắc và khảo sát th…` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/chua-vinh-ninh | `200` | `Chùa Vĩnh Ninh - Phú Thọ \| Deep Culture` | `Vĩnh Ninh Pagoda - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Vĩnh Ninh Pagoda - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-bac-cung | `200` | `Đền Bắc Cung - Phú Thọ \| Deep Culture` | `Bac Cung Temple - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Theo truyền tích, nơi thờ tự có nguồn gốc từ khoảng 2.000 năm trước; đền được xây dựng, mở…` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-di-nau | `200` | `Đền Dị Nậu - Phú Thọ \| Deep Culture` | `Dị Nậu Temple - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Dị Nậu Temple - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-du-yen | `200` | `Đền Du Yến - Phú Thọ \| Deep Culture` | `Du Yến Temple - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Du Yến Temple - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-lang-suong | `200` | `Đền Lăng Sương - Phú Thọ \| Deep Culture` | `Lăng Sương Temple - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (11 đoạn): `Lăng Sương Temple - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-ngu-doi | `200` | `Đền Ngự Dội - Phú Thọ \| Deep Culture` | `Ngự Dội Temple - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Ngự Dội Temple - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-tam-giang-bach-hac | `200` | `Đền Tam Giang Bạch Hạc - Phú Thọ \| Deep Culture` | `Tam Giang Bach Hac Temple - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỉ VII` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | `200` | `Đền thờ Quốc Tổ Lạc Long Quân - Phú Thọ \| Deep Culture` | `Temple of National Ancestor Lạc Long Quân - Phu Tho \| Deep …` | Title VN: Có; Text VN lọt (16 đoạn): `Temple of National Ancestor Lạc Long Quân - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-thuong-bong-lai | `200` | `Đền Thượng Bồng Lai - Phú Thọ \| Deep Culture` | `Thượng Bồng Lai Temple - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Thượng Bồng Lai Temple - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dinh-huong-canh | `200` | `Đình Hương Canh - Phú Thọ \| Deep Culture` | `Huong Canh Communal House - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `khoảng thế kỷ XVII, XVIII` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dinh-tho-tang | `200` | `Đình Thổ Tang - Phú Thọ \| Deep Culture` | `Tho Tang Communal House - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `thế kỷ XVII` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dong-tien-phi | `200` | `Động Tiên Phi - Phú Thọ \| Deep Culture` | `Tien Phi Cave - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `phát hiện năm 1982` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/hang-xom-trai | `200` | `Hang Xóm Trại - Phú Thọ \| Deep Culture` | `Xóm Trại Cave - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Xóm Trại Cave - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | `200` | `Khu di tích lịch sử Đền Hùng - Phú Thọ \| Deep Culture` | `Hung Kings Temple Historical Relic Site - Phu Tho \| Deep Cu…` | Title VN: Không; Text VN lọt (7 đoạn): `Quần thể hình thành và được tu bổ qua nhiều thời kỳ; chưa thể quy toàn bộ Khu di tích về m…` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/khu-di-tich-quoc-gia-dac-biet-tay-thien | `200` | `Khu di tích Quốc Gia Đặc Biệt Tây Thiên - Phú Thọ \| Deep Cu…` | `Tay Thien Special National Heritage Site - Phu Tho \| Deep C…` | Title VN: Không; Text VN lọt (5 đoạn): `Khoảng thời Lý-Trần` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/lang-co-hung-lo | `200` | `Làng cổ Hùng Lô - Phú Thọ \| Deep Culture` | `Hùng Lô Ancient Village - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Hùng Lô Ancient Village - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/lang-co-son-vi | `200` | `Làng cổ Sơn Vi - Phú Thọ \| Deep Culture` | `Son Vi Ancient Village - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỉ II - I TCN` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/thap-binh-son | `200` | `Tháp Bình Sơn - Phú Thọ \| Deep Culture` | `Binh Son Tower - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thế kỉ XIV-XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | `200` | `Thiền viện Trúc Lâm Tây Thiên - Phú Thọ \| Deep Culture` | `Truc Lam Tay Thien Zen Monastery - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2004` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-bao-linh | `200` | `Chùa Bảo Linh - Quảng Ngãi \| Deep Culture` | `Bảo Linh Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Bảo Linh Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-buu-chau | `200` | `Chùa Bửu Châu - Quảng Ngãi \| Deep Culture` | `Buu Chau Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Đầu thế kỷ XIX` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-buu-hoa | `200` | `Chùa Bửu Hoà - Quảng Ngãi \| Deep Culture` | `Buu Hoa Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1958` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-dieu-giac | `200` | `Chùa Diệu Giác - Quảng Ngãi \| Deep Culture` | `Diệu Giác Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Diệu Giác Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-hai-lam | `200` | `Chùa Hải Lâm - Quảng Ngãi \| Deep Culture` | `Hải Lâm Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Hải Lâm Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-hoa-nghiem | `200` | `Chùa Hoa Nghiêm - Quảng Ngãi \| Deep Culture` | `Hoa Nghiêm Temple - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Hoa Nghiêm Temple - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-khanh-van | `200` | `Chùa Khánh Vân - Quảng Ngãi \| Deep Culture` | `Khánh Vân Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Khánh Vân Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-long-an | `200` | `Chùa Long An - Quảng Ngãi \| Deep Culture` | `Long An Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Thế kỷ XVIII` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-minh-duc | `200` | `Chùa Minh Đức - Quảng Ngãi \| Deep Culture` | `Minh Duc Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2019` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-pho-hai | `200` | `Chùa Phổ Hải - Quảng Ngãi \| Deep Culture` | `Phổ Hải Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Phổ Hải Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-pho-quang | `200` | `Chùa Phổ Quang - Quảng Ngãi \| Deep Culture` | `Phổ Quang Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Phổ Quang Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-phuoc-loc | `200` | `Chùa Phước Lộc - Quảng Ngãi \| Deep Culture` | `Phước Lộc Pagoda - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Phước Lộc Pagoda - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-thien-an | `200` | `Chùa Thiên Ấn - Quảng Ngãi \| Deep Culture` | `Thien An Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1716` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-vinh-an | `200` | `Chùa Vĩnh Ân - Quảng Ngãi \| Deep Culture` | `Vinh An Pagoda - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1972` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | `200` | `Điện Thờ Phật Mẫu Lý Sơn - Quảng Ngãi \| Deep Culture` | `Lý Sơn Mother Buddha Temple - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Lý Sơn Mother Buddha Temple - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/nha-tho-quang-ngai | `200` | `Nhà thờ Quảng Ngãi - Quảng Ngãi \| Deep Culture` | `Quang Ngai Church - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1941` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | `200` | `Nhà trưng bày Đội Hoàng Sa Bắc Hải - Quảng Ngãi \| Deep Cult…` | `Hoang Sa Bac Hai Flotilla Exhibition House - Quang Ngai \| D…` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2010` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | `200` | `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới…` | `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới…` | Title VN: Có; Text VN lọt (49 đoạn): `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/thanh-co-quang-ngai | `200` | `Thành cổ Quảng Ngãi - Quảng Ngãi \| Deep Culture` | `Quang Ngai Ancient Citadel - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1807` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/thanh-that-ly-son | `200` | `Thánh thất Lý Sơn - Quảng Ngãi \| Deep Culture` | `Ly Son Holy House - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1931` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/tinh-xa-ngoc-duc | `200` | `Tịnh Xá Ngọc Đức - Quảng Ngãi \| Deep Culture` | `Ngoc Duc Tinh Xa - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1972` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/tinh-xa-ngoc-nghia | `200` | `Tịnh xá Ngọc Nghĩa - Quảng Ngãi \| Deep Culture` | `Ngoc Nghia Tinh Xa - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (8 đoạn): `Năm 1964` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/bao-tang-quang-ninh | `200` | `Bảo Tàng Quảng Ninh - Quảng Ninh \| Deep Culture` | `Quang Ninh Museum - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1960` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-bac-ma | `200` | `Chùa Bắc Mã - Quảng Ninh \| Deep Culture` | `Bac Ma Pagoda - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Cuối thế kỷ XIV` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-bao-hai-linh-thong | `200` | `Chùa Bảo Hải Linh Thông - Quảng Ninh \| Deep Culture` | `Bảo Hải Linh Thông Pagoda - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Bảo Hải Linh Thông Pagoda - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-cai-bau | `200` | `Chùa Cái Bầu - Quảng Ninh \| Deep Culture` | `Cái Bầu Pagoda - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Cái Bầu Pagoda - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-chanh | `200` | `Chùa Chanh - Quảng Ninh \| Deep Culture` | `Chanh Pagoda - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `cuối thế kỷ XVII` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-dong-phuc | `200` | `Chùa Đống Phúc - Quảng Ninh \| Deep Culture` | `Dong Phuc Pagoda - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `cuối thế kỷ XI` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-pha-thien | `200` | `Chùa Phả Thiên - Quảng Ninh \| Deep Culture` | `Pha Thien Pagoda - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1942` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-quan-ngoc-thanh | `200` | `Chùa - quán Ngọc Thanh - Quảng Ninh \| Deep Culture` | `Ngoc Thanh Pagoda - Temple - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Thời nhà Lý` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-quynh-lam | `200` | `Chùa Quỳnh Lâm - Quảng Ninh \| Deep Culture` | `Quynh Lam Pagoda - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `thời vua Lý Thần Tông` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-trung-tiet | `200` | `Chùa Trung Tiết - Quảng Ninh \| Deep Culture` | `Trung Tiết Pagoda - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Trung Tiết Pagoda - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-an-bien | `200` | `Đền An Biên - Quảng Ninh \| Deep Culture` | `An Bien Temple - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `- quán Ngọc Thanh Pagoda` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-an-sinh | `200` | `Đền An Sinh - Quảng Ninh \| Deep Culture` | `An Sinh Temple - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1381` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-cap-tien | `200` | `Đền Cặp Tiên - Quảng Ninh \| Deep Culture` | `Cặp Tiên Temple - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Cặp Tiên Temple - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-cua-ong | `200` | `Đền Cửa Ông - Quảng Ninh \| Deep Culture` | `Cua Ong Temple - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Thời nhà Trần` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | `200` | `Đền Đức Ông Trần Quốc Nghiễn - Quảng Ninh \| Deep Culture` | `Temple of Lord Tran Quoc Nghien - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Cuối thế kỉ XIII` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/dinh-den-cong | `200` | `Đình Đền Công - Quảng Ninh \| Deep Culture` | `Đền Công Communal House - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Đền Công Communal House - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/dinh-yen-giang | `200` | `Đình Yên Giang - Quảng Ninh \| Deep Culture` | `Yen Giang Communal House - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `thế kỷ thứ XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/mieu-tien-cong | `200` | `Miếu Tiên Công - Quảng Ninh \| Deep Culture` | `Tien Cong Shrine - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1804` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/nha-tho-giao-xu-hon-gai | `200` | `Nhà thờ Giáo xứ Hòn Gai - Quảng Ninh \| Deep Culture` | `Hon Gai Parish Church - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1933` |
| https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/thai-mieu-nha-tran | `200` | `Thái miếu nhà Trần - Quảng Ninh \| Deep Culture` | `Thái Miếu of the Trần Dynasty - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Thái Miếu of the Trần Dynasty - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | `200` | `Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê - Hà…` | `Ram bánh mướt Hà Tĩnh – Crispy and Soft in One Bite of Home …` | Title VN: Có; Text VN lọt (18 đoạn): `Ram bánh mướt Hà Tĩnh – Crispy and Soft in One Bite of Home - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/ro-bam-nghe-thuat-kich-mua-co-dien-cua-nguoi-khmer-nam-bo | `200` | `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ -…` | `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ -…` | Title VN: Có; Text VN lọt (20 đoạn): `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | `200` | `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc …` | `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc …` | Title VN: Có; Text VN lọt (56 đoạn): `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc thang Đông Bắc - Nationwide \|…` |
| https://v3-deepculture.vercel.app/en/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | `200` | `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Toàn qu…` | `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Nationw…` | Title VN: Có; Text VN lọt (34 đoạn): `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | `200` | `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Lo…` | `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Lo…` | Title VN: Có; Text VN lọt (28 đoạn): `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Long - Nationwide \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/ban-hua-tat | `200` | `Bản Hua Tạt - Sơn La \| Deep Culture` | `Hua Tạt Village - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Hua Tạt Village - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/ban-vat | `200` | `Bản Vặt - Sơn La \| Deep Culture` | `Vặt Village - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Vặt Village - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/bao-tang-son-la | `200` | `Bảo tàng Sơn La - Sơn La \| Deep Culture` | `Son La Museum - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1985` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/cho-dem-moc-chau | `200` | `Chợ đêm Mộc Châu - Sơn La \| Deep Culture` | `Moc Chau Night Market - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Năm 2022` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/chua-phuong-hoang | `200` | `Chùa Phượng Hoàng - Sơn La \| Deep Culture` | `Phượng Hoàng Pagoda - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Phượng Hoàng Pagoda - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-ha | `200` | `Đền Hạ - Sơn La \| Deep Culture` | `Ha Temple - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Tượng Quan Âm` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-nang-han | `200` | `Đền Nàng Han - Sơn La \| Deep Culture` | `Nang Han Temple - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Hạ Temple` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-tho-vua-le-thai-tong | `200` | `Đền thờ Vua Lê Thái Tông - Sơn La \| Deep Culture` | `Temple of King Lê Thái Tông - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Temple of King Lê Thái Tông - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/di-tich-tay-tien | `200` | `Di tích Tây Tiến - Sơn La \| Deep Culture` | `Tay Tien Relic Site - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2006` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/don-moc-ly | `200` | `Đồn Mộc Lỵ - Sơn La \| Deep Culture` | `Moc Ly Fort - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1951` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/hang-doi | `200` | `Hang Dơi - Sơn La \| Deep Culture` | `Bat Cave - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1952` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | `200` | `Khu du lịch Đồi Thông Bản Áng - Sơn La \| Deep Culture` | `Ban Ang Pine Hill Tourist Area - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 2008` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/linh-son-thuy-tu | `200` | `Linh Sơn Thủy Từ - Sơn La \| Deep Culture` | `Linh Son Thuy Tu Temple - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Quỳnh Nhai Commune, Sơn La Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/nha-tu-son-la | `200` | `Nhà tù Sơn La - Sơn La \| Deep Culture` | `Son La Prison - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1908` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/quang-truong-tay-bac | `200` | `Quảng trường Tây Bắc - Sơn La \| Deep Culture` | `Tay Bac Square - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2019` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/truc-lam-hang-tech | `200` | `Trúc Lâm Hàng Tếch - Sơn La \| Deep Culture` | `Truc Lam Hang Tech Zen Monastery - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Tô Hiệu Ward, Sơn La City` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/truc-lam-hung-quoc | `200` | `Trúc Lâm Hưng Quốc - Sơn La \| Deep Culture` | `Truc Lam Hung Quoc Zen Monastery - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Bản Sẳng, Chiềng Sinh Ward, Sơn La Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | `200` | `Tượng đài Lào - Việt (Lao Kho) - Sơn La \| Deep Culture` | `Lao - Vietnam Monument (Lao Kho) - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 2012` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | `200` | `Tượng đài Thanh niên xung phong - Sơn La \| Deep Culture` | `Thanh Nien Xung Phong Monument - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2021` |
| https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-quan-am | `200` | `Tượng Quan Âm - Sơn La \| Deep Culture` | `Quan Yin Statue - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2020` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-bao-phap | `200` | `Chùa Bảo Pháp - Tây Ninh \| Deep Culture` | `Bao Phap Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1904` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-binh-an | `200` | `Chùa Bình An - Tây Ninh \| Deep Culture` | `Binh An Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1970` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-cam-phong | `200` | `Chùa Cẩm Phong - Tây Ninh \| Deep Culture` | `Cam Phong Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Đầu Tk XX` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hang | `200` | `Chùa Hang - Tây Ninh \| Deep Culture` | `Hang Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Bình Minh Ward, Tây Ninh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hiep-long | `200` | `Chùa Hiệp Long - Tây Ninh \| Deep Culture` | `Hiep Long Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 2014` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hoa-dong | `200` | `Chùa Hòa Đồng - Tây Ninh \| Deep Culture` | `Hoa Dong Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 2008` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-long-an | `200` | `Chùa Long An - Tây Ninh \| Deep Culture` | `Long An Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Long An Pagoda is located at 59 Hai Ba Trung Street, Long An Ward, Tay Ninh Province, in w…` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-phap-bao | `200` | `Chùa Pháp Bảo - Tây Ninh \| Deep Culture` | `Pháp Bảo Pagoda - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (12 đoạn): `Pháp Bảo Pagoda - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-quan-am | `200` | `Chùa Quan Âm - Tây Ninh \| Deep Culture` | `Quan Am Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1917` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-chau | `200` | `Chùa Thiên Châu - Tây Ninh \| Deep Culture` | `Thien Chau Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1969` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-khanh | `200` | `Chùa Thiên Khánh - Tây Ninh \| Deep Culture` | `Thiên Khánh Pagoda - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Thiên Khánh Pagoda - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | `200` | `Chùa Thiền Lâm (Chùa Gò Kén) - Tây Ninh \| Deep Culture` | `Thien Lam Pagoda (Go Ken Pagoda) - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1904` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/dia-dao-an-thoi | `200` | `Địa đạo An Thới - Tây Ninh \| Deep Culture` | `An Thoi Tunnels - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1961` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | `200` | `Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam - Tây Nin…` | `Southern Central Office Historical Relic Site - Tay Ninh \| …` | Title VN: Không; Text VN lọt (3 đoạn): `Năm 1961` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | `200` | `Linh Sơn Phước Trung Tự - Tây Ninh \| Deep Culture` | `Linh Son Phuoc Trung Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Bình Minh Ward, Tây Ninh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/linh-son-tien-thach-tu | `200` | `Linh Sơn Tiên Thạch Tự - Tây Ninh \| Deep Culture` | `Linh Son Tien Thach Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Bình Minh Ward, Tây Ninh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/long-chau-phuoc-trung-tu | `200` | `Long Châu Phước Trung Tự - Tây Ninh \| Deep Culture` | `Long Chau Phuoc Trung Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Bình Minh Ward, Tây Ninh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/quan-am-tu | `200` | `Quan Âm Tự - Tây Ninh \| Deep Culture` | `Quan Am Pagoda - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Bình Minh Ward, Tây Ninh Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/tinh-xa-truc-lam | `200` | `Tịnh xá Trúc Lâm - Tây Ninh \| Deep Culture` | `Truc Lam Tinh Xa - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Năm 1972` |
| https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/toa-thanh-tay-ninh | `200` | `Tòa Thánh Tây Ninh - Tây Ninh \| Deep Culture` | `Tay Ninh Holy See - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (2 đoạn): `Năm 1926` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | `200` | `Bảo tàng ATK Định Hóa - Thái Nguyên \| Deep Culture` | `ATK Dinh Hoa Museum - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 1997` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | `200` | `Bảo tàng Văn hóa các Dân tộc Việt Nam - Thái Nguyên \| Deep …` | `Vietnam Museum of Ethnology - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1963` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-hang | `200` | `Chùa Hang - Thái Nguyên \| Deep Culture` | `Hang Pagoda - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (21 đoạn): `Quốc lộ 1B, Linh Sơn Ward, Thái Nguyên Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-ho-lenh | `200` | `Chùa Hộ Lệnh - Thái Nguyên \| Deep Culture` | `Hộ Lệnh Pagoda - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Hộ Lệnh Pagoda - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-huong-ap-van-xuan-tu | `200` | `Chùa Hương Ấp - Vạn Xuân Tự - Thái Nguyên \| Deep Culture` | `Huong Ap Pagoda - Van Xuan Tu - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Khoảng Thế kỷ VI (thời vua Lý Nam Đế)` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-onghong-long-tu | `200` | `Chùa Ông(Hồng Long Tự) - Thái Nguyên \| Deep Culture` | `Ong Pagoda (Hong Long Temple) - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Phan Đình Phùng Ward, Thái Nguyên Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-duom | `200` | `Đền Đuổm - Thái Nguyên \| Deep Culture` | `Đuổm Temple - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Đuổm Temple - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-luu-nhan-chu | `200` | `Đền Lưu Nhân Chú - Thái Nguyên \| Deep Culture` | `Luu Nhan Chu Temple - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Khoảng thế kỷ thứ XV` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | `200` | `Đền Mục thờ Đức Vua Lý Nam Đế - Thái Nguyên \| Deep Culture` | `Mục Temple dedicated to King Lý Nam Đế - Thai Nguyen \| Deep…` | Title VN: Có; Text VN lọt (15 đoạn): `Mục Temple dedicated to King Lý Nam Đế - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-doi-na-pau | `200` | `Di tích Đồi Nà Pậu - Thái Nguyên \| Deep Culture` | `Nà Pậu Hill Relic - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Nà Pậu Hill Relic - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-lich-su-dinh-lang-quang | `200` | `Di tích lịch sử Đình làng Quặng - Thái Nguyên \| Deep Cultur…` | `Historical Relic of Quang Village Communal House - Thai Nguy…` | Title VN: Không; Text VN lọt (8 đoạn): `Khoảng năm 1945` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | `200` | `Di tích lịch sử Quốc gia Bản Ca - Thái Nguyên \| Deep Cultur…` | `Bản Ca National Historical Site - Thai Nguyen \| Deep Cultur…` | Title VN: Có; Text VN lọt (21 đoạn): `Bản Ca National Historical Site - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | `200` | `Di tích Nhà tù Chợ Chu - Thái Nguyên \| Deep Culture` | `Chợ Chu Prison Relic - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Chợ Chu Prison Relic - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/dinh-phuong-do | `200` | `Đình Phương Độ - Thái Nguyên \| Deep Culture` | `Phuong Do Communal House - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thời Hậu Lê, khoảng năm 1511, đầu thế kỷ XVI` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/dinh-xuan-la | `200` | `Đình Xuân La - Thái Nguyên \| Deep Culture` | `Xuan La Communal House - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Thời Lê, khoảng thế kỷ XV` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/doi-che-tan-cuong | `200` | `Đồi chè Tân Cương - Thái Nguyên \| Deep Culture` | `Tan Cuong Tea Hill - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (5 đoạn): `Năm 1971` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/khu-di-tich-27-7 | `200` | `Khu Di tích 27-7 - Thái Nguyên \| Deep Culture` | `27-7 Historical Site - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Bàn Cờ Residential Group, Đại Phúc Commune, Thái Nguyên Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/khu-di-tich-lich-su-pham-van-dong | `200` | `Khu di tích lịch sử Phạm Văn Đồng - Thái Nguyên \| Deep Cult…` | `Pham Van Dong Historical Relic Site - Thai Nguyen \| Deep Cu…` | Title VN: Không; Text VN lọt (6 đoạn): `ATK Định Hóa Museum` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/khu-di-tich-lich-su-quoc-gia-60-liet-si-tnxp-dai-doi-915-doi-91-bac-thai | `200` | `Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Độ…` | `National Historical Relic Site of 60 Fallen Youth Volunteers…` | Title VN: Không; Text VN lọt (3 đoạn): `Văn hóa các Dân tộc Việt Nam Museum` |
| https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | `200` | `Làng nghề truyền thống bánh chưng Bờ Đậu - Thái Nguyên \| De…` | `Bờ Đậu Traditional Bánh Chưng Craft Village - Thai Nguyen \|…` | Title VN: Có; Text VN lọt (19 đoạn): `Bờ Đậu Traditional Bánh Chưng Craft Village - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/bao-tang-thanh-hoa | `200` | `Bảo tàng Thanh Hóa - Thanh Hóa \| Deep Culture` | `Thanh Hoa Museum - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1982` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-dai-bi | `200` | `Chùa Đại Bi - Thanh Hóa \| Deep Culture` | `Đại Bi Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Đại Bi Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-khai-minh | `200` | `Chùa Khải Minh - Thanh Hóa \| Deep Culture` | `Khải Minh Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Khải Minh Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-khai-nam | `200` | `Chùa Khải Nam - Thanh Hóa \| Deep Culture` | `Khải Nam Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Khải Nam Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-lai-thanh | `200` | `Chùa Lại Thành - Thanh Hóa \| Deep Culture` | `Lại Thành Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Lại Thành Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-sung-nghiem | `200` | `Chùa Sùng Nghiêm - Thanh Hóa \| Deep Culture` | `Sùng Nghiêm Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Sùng Nghiêm Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-tang-phuc | `200` | `Chùa Tăng Phúc - Thanh Hóa \| Deep Culture` | `Tang Phuc Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-thanh-ha | `200` | `Chùa Thanh Hà - Thanh Hóa \| Deep Culture` | `Thanh Hà Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Thanh Hà Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-thien-phuc | `200` | `Chùa Thiên Phúc - Thanh Hóa \| Deep Culture` | `Thiên Phúc Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Thiên Phúc Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-tranh | `200` | `Chùa Tranh - Thanh Hóa \| Deep Culture` | `Tranh Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Hàm Rồng Ward, Thanh Hóa Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-voi | `200` | `Chùa Voi - Thanh Hóa \| Deep Culture` | `Voi Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Quảng Phú Ward, Thanh Hóa Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-vom | `200` | `Chùa Vồm - Thanh Hóa \| Deep Culture` | `Vồm Pagoda - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Vồm Pagoda - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | `200` | `Đài tưởng niệm Mẹ Việt Nam - Thanh Hóa \| Deep Culture` | `Vietnamese Mother Memorial - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Hàm Rồng Ward, Thanh Hóa Province` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-ba-trieu | `200` | `Đền Bà Triệu - Thanh Hóa \| Deep Culture` | `Ba Trieu Temple - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 248` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-co-tien | `200` | `Đền Cô Tiên - Thanh Hóa \| Deep Culture` | `Lady Fairy Temple - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (6 đoạn): `Năm 1600` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-tho-an-duong-vuong | `200` | `Đền thờ An Dương Vương - Thanh Hóa \| Deep Culture` | `An Dương Vương Temple - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `An Dương Vương Temple - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-tho-tong-duy-tan | `200` | `Đền thờ Tống Duy Tân - Thanh Hóa \| Deep Culture` | `Tống Duy Tân Temple - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Tống Duy Tân Temple - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/di-tich-lam-kinh | `200` | `Di tích Lam Kinh - Thanh Hóa \| Deep Culture` | `Lam Kinh Relic Site - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 1433` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/dinh-chua-luong-trung | `200` | `Đình Chùa Lương Trung - Thanh Hóa \| Deep Culture` | `Luong Trung Communal House and Pagoda - Thanh Hoa \| Deep Cu…` | Title VN: Không; Text VN lọt (4 đoạn): `Năm 0` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/dong-son-co-tu | `200` | `Đông Sơn Cổ Tự - Thanh Hóa \| Deep Culture` | `Đông Sơn Ancient Temple - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Đông Sơn Ancient Temple - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | `200` | `Thiền viện Trúc Lâm Hàm Rồng - Thanh Hóa \| Deep Culture` | `Truc Lam Ham Rong Zen Monastery - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (7 đoạn): `Năm 2010` |
| https://v3-deepculture.vercel.app/en/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | `200` | `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Toàn q…` | `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Nation…` | Title VN: Có; Text VN lọt (5 đoạn): `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | `200` | `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Toàn …` | `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Natio…` | Title VN: Có; Text VN lọt (18 đoạn): `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | `200` | `THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG…` | `THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG…` | Title VN: Không; Text VN lọt (25 đoạn): `Thịt Chua Thanh Sơn Phú Thọ - A Culinary Imprint of the Mường People` |
| https://v3-deepculture.vercel.app/en/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | `200` | `Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ - Lạng …` | `Fragrant Roast Duck of Lang Son - A Delicious Dish That Leav…` | Title VN: Không; Text VN lọt (8 đoạn): `Roast Duck with Mắc Mật Leaves – The Flavor of Mountain Forests on the Meals of Xứ Lạng` |
| https://v3-deepculture.vercel.app/en/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | `200` | `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc …` | `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc …` | Title VN: Có; Text VN lọt (42 đoạn): `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc Lô Lô - Nationwide \| Deep Cul…` |
| https://v3-deepculture.vercel.app/en/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | `200` | `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn v…` | `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn v…` | Title VN: Có; Text VN lọt (25 đoạn): `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn và hồn làng Tây Nguyên - Nation…` |
| https://v3-deepculture.vercel.app/en/van-hoa/trang-an-trong-danh-sach-100-di-san-dia-chat-cua-iugs | `200` | `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh…` | `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh…` | Title VN: Có; Text VN lọt (10 đoạn): `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/truyen-thong-va-hien-dai-trong-doi-song-van-hoa-viet-nam | `200` | `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - T…` | `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - N…` | Title VN: Có; Text VN lọt (12 đoạn): `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/tuong-nghe-thuat-san-khau-uoc-le-qua-loi-ca-va-hoa-trang | `200` | `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - …` | `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - …` | Title VN: Có; Text VN lọt (25 đoạn): `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/van-hoa-dan-toc-mong-sac-mau-ban-sac-giua-dai-ngan | `200` | `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Toàn q…` | `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Nation…` | Title VN: Có; Text VN lọt (30 đoạn): `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Nationwide \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | `200` | `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lạng …` | `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lang …` | Title VN: Có; Text VN lọt (26 đoạn): `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lang Son \| Deep Culture` |
| https://v3-deepculture.vercel.app/en/van-hoa/viet-nam-dat-muc-tieu-them-it-nhat-5-di-san-the-gioi-truoc-nam-2030 | `200` | `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước …` | `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước …` | Title VN: Có; Text VN lọt (12 đoạn): `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước năm 2030 - Nationwide \| Deep …` |
| https://v3-deepculture.vercel.app/en/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | `200` | `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Toàn q…` | `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Nation…` | Title VN: Có; Text VN lọt (14 đoạn): `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Nationwide \| Deep Culture` |

</details>

