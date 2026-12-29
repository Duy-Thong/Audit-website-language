# Báo cáo Kiểm thử Ngôn ngữ: Français (fr)

## 1. Tổng quan

- **URL gốc kiểm thử**: `https://v3-deepculture.vercel.app/fr` (so sánh với `https://v3-deepculture.vercel.app/vi`)
- **Từ điển i18n (`data/i18n/fr.json`)**: `723/723` keys
- **Lỗi i18n JSON**: Critical: **0** | Major: **17** | Minor: **13**
- **Trang chức năng (`16` routes)**: **16/16** trang có vấn đề ngôn ngữ/metadata
- **Trang `/van-hoa/*` (`659` routes)**: Đã tải **659/659** (Redirect 307/308: **0**). Số trang lẫn tiếng Việt: **658** (trong đó `<title>` tiếng Việt: **533**)

## 2. Chi tiết Lỗi trên các Trang Chức năng (kèm URL & So sánh `vi` vs `fr`)

### `/`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Deep Culture - Nền tảng Di sản Văn hóa Việt Nam`
  - `fr`: `Deep Culture - Plateforme du patrimoine culturel vietnamien` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá chiều sâu văn hóa Việt Nam qua bản đồ văn hóa số, dòng chảy thời gian và kho tri thức di sản các vùng miền.`
  - `fr`: `Découvrez la culture vietnamienne en profondeur grâce à la carte culturelle numérique, au fil du temps et aux savoirs patrimoniaux régionaux.` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (45 đoạn)**:
  - `Têt Vietnamien 2027`
  - `Nhà thờ Lòng Sông`
  - `Tháp Đôi (Tháp Hưng Thạnh)`
  - `Cầu Trường Tiền (cầu Tràng Tiền)`
  - `Chùa Thiên Mụ (chùa Linh Mụ)`
  - `Cửa Hiển Nhơn`
  - `Hô Chi Minh-Ville`
  - `Pagode Minh Đức`
  - `Pagode Côn Sơn`
  - `Pagode Phước Lộc`
  - `Église de Quảng Ngãi`
  - `Pagode Hải Lâm`
  - `Pagode Sùng Nghiêm`
  - `Tu viện Khánh An - Dấu ấn kiến trúc gỗ cổ truyền và tháp chuông thanh tịnh`
  - `Ngã ba Đồng Lộc - Tọa độ lửa bất tử trên tuyến đường Trường Sơn lịch sử`
  - `Tháp Tường Long - Ngọn bảo tháp nghìn năm trên đỉnh núi Long Sơn Đồ Sơn`
  - `Nhà thờ Mằng Lăng - Thánh đường Gothic cổ kính lưu giữ sách chữ Quốc ngữ đầu tiên`
  - `Chùa Minh Đức - Công trình tâm linh kỳ vĩ với đại tượng Quan Âm trên đỉnh Thiên Mã`
  - `Suối Vàng - Thác Tình Yêu: Vẻ đẹp huyền thoại giữa Vườn quốc gia Hoàng Liên`
  - `Khoảnh khắc đoàn viên: Sum họp gia đình ấm áp ngày Tết`
  - _...và 25 đoạn khác_

### `/chat`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/chat
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/chat
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Trợ lý Deep Culture \| Deep Culture`
  - `fr`: `Assistant IA Deep Culture \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Trợ lý AI tra cứu tri thức di tích lịch sử, lễ hội và văn hóa Việt Nam trên Deep Culture.`
  - `fr`: `Assistant IA pour explorer les vestiges historiques, festivals et savoirs culturels vietnamiens sur Deep Culture.` 
- **Text tiếng Việt bị sót trên trang `fr` (1 đoạn)**:
  - `Têt Vietnamien 2027`

### `/cong-dong`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/cong-dong
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/cong-dong
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Cộng đồng \| Deep Culture`
  - `fr`: `Communauté \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Không gian kết nối chuyên gia, nhà nghiên cứu và cộng đồng yêu văn hóa Việt.`
  - `fr`: `Un espace réunissant experts, chercheurs et passionnés du patrimoine culturel vietnamien.` 
- **Text tiếng Việt bị sót trên trang `fr` (47 đoạn)**:
  - `Têt Vietnamien 2027`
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
  - _...và 27 đoạn khác_

### `/cong-dong/khoanh-khac`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/cong-dong/khoanh-khac
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/cong-dong/khoanh-khac
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture`
  - `fr`: `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá toàn bộ khoảnh khắc check-in văn hóa và di sản được cộng đồng Deep Culture chia sẻ trên khắp Việt Nam.`
  - `fr`: `Khám phá toàn bộ khoảnh khắc check-in văn hóa và di sản được cộng đồng Deep Culture chia sẻ trên khắp Việt Nam.` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (3 đoạn)**:
  - `Tất cả khoảnh khắc \| Cộng đồng \| Deep Culture`
  - `Têt Vietnamien 2027`
  - `Đang tải khoảnh khắc...`

### `/dong-chay-thoi-gian`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/dong-chay-thoi-gian
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/dong-chay-thoi-gian
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Dòng chảy thời gian - Di sản xưa và nay \| Deep Culture`
  - `fr`: `Fil du temps - Restauration du patrimoine \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Ứng dụng công nghệ tái hiện, đối chiếu ảnh tư liệu xưa và diện mạo hôm nay của các di sản văn hóa Việt Nam qua dòng chảy thời gian.`
  - `fr`: `L'IA au service de la reconstruction, de la comparaison d'archives historiques et de la restauration du patrimoine culturel vietnamien au fil du temps.` 
- **Text tiếng Việt bị sót trên trang `fr` (9 đoạn)**:
  - `Têt Vietnamien 2027`
  - `Nhà thờ Lòng Sông`
  - `Tháp Đôi (Tháp Hưng Thạnh)`
  - `Cầu Trường Tiền (cầu Tràng Tiền)`
  - `Chùa Thiên Mụ (chùa Linh Mụ)`
  - `Cửa Hiển Nhơn`
  - `Đại Nội Huế`
  - `Phu Văn Lâu`
  - `Cầu Long Biên`

### `/hoc-tieng-viet`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/hoc-tieng-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/hoc-tieng-viet
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Học tiếng Việt \| Deep Culture`
  - `fr`: `Apprendre le vietnamien \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Học tiếng Việt cùng Tiếng Việt TV: luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt.`
  - `fr`: `Apprenez le vietnamien avec Tieng Viet TV : entraînez votre prononciation et discutez avec l'IA dans des situations quotidiennes de la vie vietnamienne.` 
- **Text tiếng Việt bị sót trên trang `fr` (8 đoạn)**:
  - `Têt Vietnamien 2027`
  - `Cộng đồng Deep Culture`
  - `Học tiếng Việt cùng Tiếng Việt TV`
  - `Từ lời chào đến câu chuyện bên mâm cơm, luyện phát âm và trò chuyện cùng AI qua những tình huống quen thuộc trong đời sống người Việt.`
  - `Khám phá Tiếng Việt TV`
  - `(mở trong thẻ mới)`
  - `Tải ứng dụng`
  - `Tiếng Việt TV (mở trong thẻ mới)`

### `/ke-chuyen`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Kể chuyện văn hóa \| Deep Culture`
  - `fr`: `Récits culturels \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá các bài viết, video và infographic kể chuyện chiều sâu văn hóa số và di sản Việt Nam.`
  - `fr`: `Découvrez des articles, vidéos et infographies explorant la culture numérique et le patrimoine vietnamien.` 
- **Text tiếng Việt bị sót trên trang `fr` (16 đoạn)**:
  - `Têt Vietnamien 2027`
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
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/di-le-dau-nam-net-dep-tam-linh-trong-doi-song-nguoi-viet
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture`
  - `fr`: `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (18 đoạn)**:
  - `Đi lễ đầu năm: Nét đẹp tâm linh trong đời sống người Việt \| Deep Culture`
  - `Têt Vietnamien 2027`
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
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/mua-nao-thuc-nay-nep-an-thuan-theo-nhip-dat-troi
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture`
  - `fr`: `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (28 đoạn)**:
  - `Mùa nào thức nấy: Nếp ăn thuận theo nhịp đất trời \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 8 đoạn khác_

### `/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/phong-tuc-cuoi-hoi-cua-nguoi-viet
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Phong tục cưới hỏi của người Việt \| Deep Culture`
  - `fr`: `Phong tục cưới hỏi của người Việt \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (37 đoạn)**:
  - `Phong tục cưới hỏi của người Việt \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 17 đoạn khác_

### `/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/phong-tuc-dot-vang-ma-trong-doi-song-van-hoa-viet-nam
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture`
  - `fr`: `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (25 đoạn)**:
  - `Phong tục đốt vàng mã trong đời sống văn hóa Việt Nam \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 5 đoạn khác_

### `/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/quan-niem-ve-an-cu-lac-nghiep
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture`
  - `fr`: `Quan niệm về “An cư lạc nghiệp” \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (25 đoạn)**:
  - `Quan niệm về “An cư lạc nghiệp” \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 5 đoạn khác_

### `/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/tu-mai-dinh-den-tinh-lang-o-mien-que-bac-bo
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture`
  - `fr`: `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (22 đoạn)**:
  - `Từ mái đình đến tình làng ở miền quê Bắc Bộ \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 2 đoạn khác_

### `/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/ke-chuyen/bai-viet/van-hoa-viet-nam-di-len-tu-nen-nong-nghiep-lua-nuoc-ngan-doi
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture`
  - `fr`: `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Bài viết của Chuyên mục Kể chuyện Văn hoá`
  - `fr`: `Bài viết của Chuyên mục Kể chuyện Văn hoá` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (44 đoạn)**:
  - `Văn hóa Việt Nam - Đi lên từ nền nông nghiệp lúa nước ngàn đời \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 24 đoạn khác_

### `/tet-viet-2027`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/tet-viet-2027
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/tet-viet-2027
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Tết Việt 2027 \| Deep Culture`
  - `fr`: `Têt Vietnamien 2027 \| Deep Culture` ⚠️ **(Vẫn là tiếng Việt)**
- **So sánh `<meta description>`**:
  - `vi`: `Không gian tôn vinh văn hóa Tết Việt 2027, trò chơi dân gian, thiệp chúc Xuân và kết nối cộng đồng người Việt khắp năm châu.`
  - `fr`: `Espace dédié à la culture du Têt vietnamien 2027, aux jeux traditionnels, aux cartes de vœux et aux communautés vietnamiennes dans le monde.` ⚠️ **(Vẫn là tiếng Việt)**
- **Text tiếng Việt bị sót trên trang `fr` (21 đoạn)**:
  - `Têt Vietnamien 2027 \| Deep Culture`
  - `Têt Vietnamien 2027`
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
  - _...và 1 đoạn khác_

### `/van-hoa`
- **URL kiểm thử**: https://v3-deepculture.vercel.app/fr/van-hoa
- **URL gốc (`vi`)**: https://v3-deepculture.vercel.app/vi/van-hoa
- **HTTP Status**: `200` | **`<html lang>`**: `fr`
- **So sánh `<title>`**:
  - `vi`: `Chủ đề văn hóa Việt Nam \| Deep Culture`
  - `fr`: `Thèmes culturels du Vietnam \| Deep Culture` 
- **So sánh `<meta description>`**:
  - `vi`: `Khám phá di tích, làng nghề, bảo tàng, lễ hội, đời sống văn hóa, ẩm thực, văn hóa số, nghệ thuật và bản sắc các dân tộc Việt Nam trên Deep Culture.`
  - `fr`: `Explorez les sites historiques, villages artisanaux, musées, festivals, vie culturelle, gastronomie, culture numérique, arts et ethnies du Vietnam sur Deep Culture.` 
- **Text tiếng Việt bị sót trên trang `fr` (50 đoạn)**:
  - `Têt Vietnamien 2027`
  - `Tràng An trong danh sách 100 di sản địa chất của IUGS`
  - `Pagode Minh Đức`
  - `Pagode Côn Sơn`
  - `Pagode Phước Lộc`
  - `Église de Quảng Ngãi`
  - `Pagode Hải Lâm`
  - `Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đồng bào dân tộc Thái xứ Nghệ`
  - `Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc`
  - `Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh`
  - `Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc`
  - `Nghề gốm Bát Tràng`
  - `Institut de recherche scientifique du Tây Nguyên`
  - `Palais de l'Impératrice Nam Phương`
  - `Musée de Lâm Đồng`
  - `Musée Hô Chi Minh`
  - `Musée des Beaux-Arts de Đà Nẵng`
  - `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam`
  - `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc`
  - `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt`
  - _...và 30 đoạn khác_

## 3. So sánh Từ điển i18n (`data/i18n/vi.json` vs `data/i18n/fr.json`)

### 3.1 Lỗi Critical (rỗng / lệch placeholder) (0)

_Không có lỗi._

### 3.2 Lỗi Major (thiếu key / chưa dịch / lệch thẻ HTML / sót tiếng Việt) (17)

| Key | Bản gốc (`vi`) | Bản hiện tại (`fr`) | Lỗi |
|---|---|---|---|
| `chatbot.errRateLimit` | `Hệ thống đang nhận quá nhiều yêu cầu. Vui lòng thử lại sau ít phút.` | `Trop de requêtes. Veuillez réessayer dans quelques minutes.` | Còn sót ký tự/từ tiếng Việt |
| `chatbot.placeDetail.stopPodcast` | `Dừng Podcast` | `Arrêter le podcast` | Còn sót ký tự/từ tiếng Việt |
| `chatbot.tts.stop` | `Dừng phát` | `Arrêter` | Còn sót ký tự/từ tiếng Việt |
| `chatbot.tts.stopAria` | `Dừng phát câu trả lời` | `Arrêter l'audio` | Còn sót ký tự/từ tiếng Việt |
| `common.auth.closeDialog` | `Đóng cửa sổ đăng nhập` | `Fermer la fenêtre de connexion` | Còn sót ký tự/từ tiếng Việt |
| `common.auth.facebookSoon` | `Đăng nhập với Facebook sẽ sớm ra mắt.` | `La connexion avec Facebook sera bientôt disponible.` | Còn sót ký tự/từ tiếng Việt |
| `common.auth.googleErrRateLimit` | `Bạn thao tác quá nhanh. Vui lòng thử lại sau ít phút.` | `Trop de requêtes. Veuillez réessayer dans quelques minutes.` | Còn sót ký tự/từ tiếng Việt |
| `common.auth.googlePopupBlocked` | `Trình duyệt đang chặn cửa sổ đăng nhập Google. Vui lòng cho phép popup cho trang này (hoặc…` | `Votre navigateur a bloqué la fenêtre contextuelle de connexion Google. Veuillez autoriser …` | Còn sót ký tự/từ tiếng Việt |
| `common.nav.nguoiVietNamChau` | `Tết Việt 2027` | `Têt Vietnamien 2027` | Còn sót ký tự/từ tiếng Việt |
| `common.seo.defaultDescription` | `Khám phá chiều sâu văn hóa Việt Nam qua lăng kính công nghệ hiện đại: bản đồ văn hóa số cá…` | `Explorez la profondeur de la culture vietnamienne grâce aux technologies modernes : carte …` | Còn sót ký tự/từ tiếng Việt |
| `common.seo.nguoiVietNamChauDescription` | `Không gian tôn vinh văn hóa Tết Việt 2027, trò chơi dân gian, thiệp chúc Xuân và kết nối c…` | `Espace dédié à la culture du Têt vietnamien 2027, aux jeux traditionnels, aux cartes de vœ…` | Còn sót ký tự/từ tiếng Việt |
| `common.seo.nguoiVietNamChauTitle` | `Tết Việt 2027` | `Têt Vietnamien 2027` | Còn sót ký tự/từ tiếng Việt |
| `home.seo.description` | `Khám phá chiều sâu văn hóa Việt Nam qua bản đồ văn hóa số, dòng chảy thời gian và kho tri …` | `Découvrez la culture vietnamienne en profondeur grâce à la carte culturelle numérique, au …` | Còn sót ký tự/từ tiếng Việt |
| `keChuyen.modal.closeAria` | `Đóng cửa sổ` | `Fermer la fenêtre` | Còn sót ký tự/từ tiếng Việt |
| `restore.guest.demoSections.s3Body` | `Không chỉ mang giá trị kiến trúc, Tháp Đôi còn là công trình tôn giáo gắn liền với tín ngư…` | `Au-delà de son importance architecturale, Thap Doi servait de sanctuaire hindou intimement…` | Còn sót ký tự/từ tiếng Việt |
| `restore.guest.overviewFallback` | `{name} là một trong những công trình di sản tiêu biểu tại {province}, được tái hiện qua dò…` | `{name} est un monument patrimonial emblématique de {province}, reconstitué historiquement …` | Còn sót ký tự/từ tiếng Việt |
| `restore.modals.videoEmptySuffix` | `hiện chưa có video chuyển cảnh đi kèm. Bạn có thể xem đối chiếu ảnh xưa - nay và hồ sơ phâ…` | `ne dispose pas encore de vidéo de restauration. Vous pouvez tout de même consulter la comp…` | Còn sót ký tự/từ tiếng Việt |

### 3.3 Lỗi Minor (fallback tiếng Anh / khoảng trắng kép / dấu câu) (13)

| Key | Bản gốc (`vi`) | Bản hiện tại (`fr`) | Lỗi |
|---|---|---|---|
| `common.footer.contact` | `LIÊN HỆ` | `CONTACT` | Fallback sang tiếng Anh (`en`): `CONTACT` |
| `common.header.notifications` | `Thông báo` | `Notifications` | Fallback sang tiếng Anh (`en`): `Notifications` |
| `common.longform.imageUnit` | `ảnh` | `photos` | Fallback sang tiếng Anh (`en`): `photos` |
| `common.longform.sectionFallbackPrefix` | `Phần` | `Section` | Fallback sang tiếng Anh (`en`): `Section` |
| `heritage.categories.le-hoi` | `Lễ hội` | `Festivals` | Fallback sang tiếng Anh (`en`): `Festivals` |
| `heritage.categories.nghe-thuat` | `Nghệ thuật` | `Arts` | Fallback sang tiếng Anh (`en`): `Arts` |
| `home.timeline.fieldDimensions` | `Kích thước` | `Dimensions` | Fallback sang tiếng Anh (`en`): `Dimensions` |
| `restore.fields.culture` | `Nền văn hóa` | `Culture` | Fallback sang tiếng Anh (`en`): `Culture` |
| `restore.fields.dimensions` | `Kích thước` | `Dimensions` | Fallback sang tiếng Anh (`en`): `Dimensions` |
| `vanHoa.card.mediaPodcast` | `podcast` | `podcasts` | Fallback sang tiếng Anh (`en`): `podcasts` |
| `vanHoa.detail.media.pauseTitle` | `Tạm dừng` | `Pause` | Fallback sang tiếng Anh (`en`): `Pause` |
| `vanHoa.detail.tabs.image` | `Ảnh` | `Photos` | Fallback sang tiếng Anh (`en`): `Photos` |
| `vanHoa.detail.tabs.podcast` | `Podcast` | `Podcast (VI)` | Fallback sang tiếng Anh (`en`): `Podcast (VI)` |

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

## 5. Danh sách Trang `/van-hoa/*` có Lỗi Ngôn ngữ / Redirect (659/659 trang)

<details>
<summary>Mở danh sách đầy đủ các URL `/van-hoa/*` bị lẫn tiếng Việt hoặc lỗi (659 URLs)</summary>

| URL kiểm thử (`fr`) | Status | `<title>` gốc (`vi`) | `<title>` hiện tại (`fr`) | Chi tiết lỗi |
|---|---|---|---|---|
| https://v3-deepculture.vercel.app/fr/van-hoa/5-diem-den-mua-thu-de-kham-pha-ban-sac-van-hoa-viet-nam | `200` | `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - To…` | `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - To…` | Title VN: Có; Text VN lọt (17 đoạn): `5 điểm đến mùa thu để khám phá bản sắc văn hóa Việt Nam - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/72-nam-ngay-bac-ho-ve-phu-chu-tich-gin-giu-di-san-cua-nguoi | `200` | `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người…` | `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người…` | Title VN: Có; Text VN lọt (30 đoạn): `72 năm ngày Bác Hồ về Phủ Chủ tịch: Gìn giữ di sản của Người - Tout le pays \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/bao-tang-an-giang | `200` | `Bảo tàng An Giang - An Giang \| Deep Culture` | `Musée d'An Giang - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-binh-an | `200` | `Chùa Bình An - An Giang \| Deep Culture` | `Pagode Bình An - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-hang | `200` | `Chùa Hang - An Giang \| Deep Culture` | `Pagode Hang - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-huynh-dao | `200` | `Chùa Huỳnh Đạo - An Giang \| Deep Culture` | `Pagode Huỳnh Đạo - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Pagode Huỳnh Đạo - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | `200` | `Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture` | `Pagode Ông Bắc (Sanctuaire Bắc Đế) - An Giang \| Deep Cultur…` | Title VN: Có; Text VN lọt (14 đoạn): `Pagode Ông Bắc (Sanctuaire Bắc Đế) - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phap-hoa | `200` | `Chùa Pháp Hoa - An Giang \| Deep Culture` | `Pagode Pháp Hoa - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phat-quang | `200` | `Chùa Phật Quang - An Giang \| Deep Culture` | `Pagode Phật Quang - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Pagode Phật Quang - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phuoc-thanh | `200` | `Chùa Phước Thành - An Giang \| Deep Culture` | `Pagode Phước Thành - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Phước Thành - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-quang-te | `200` | `Chùa Quảng Tế - An Giang \| Deep Culture` | `Pagode Quảng Tế - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Quảng Tế - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-serey-meang-kolsakor | `200` | `Chùa Serey Meang Kolsakor - An Giang \| Deep Culture` | `Pagode Serey Meang Kolsakor - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-van-duc | `200` | `Chùa Vạn Đức - An Giang \| Deep Culture` | `Pagode Vạn Đức - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Vạn Đức - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-van-phuoc | `200` | `Chùa Vạn Phước - An Giang \| Deep Culture` | `Pagode Vạn Phước - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Pagode Vạn Phước - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/den-phat-ngoc | `200` | `Đền Phật Ngọc - An Giang \| Deep Culture` | `Temple du Bouddha de Jade - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/dien-preah-vihear | `200` | `Điện Preah Vihear - An Giang \| Deep Culture` | `Sanctuaire Preah Vihear - An Giang \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/mieu-ba-chua-xu-nui-sam | `200` | `Miếu Bà Chúa Xứ Núi Sam - An Giang \| Deep Culture` | `Temple de Bà Chúa Xứ au mont Sam - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Temple de Bà Chúa Xứ au mont Sam - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/nha-tho-can-xay | `200` | `Nhà thờ Cần Xây - An Giang \| Deep Culture` | `Église de Cần Xây - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Église de Cần Xây - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/tay-an-co-tu | `200` | `Tây An Cổ Tự - An Giang \| Deep Culture` | `Pagode ancienne Tây An - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Pagode ancienne Tây An - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/thien-vien-truc-lam-an-giang | `200` | `Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture` | `Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/tinh-xa-buu-vien | `200` | `Tịnh Xá Bửu Viên - An Giang \| Deep Culture` | `Monastère bouddhiste Bửu Viên - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Monastère bouddhiste Bửu Viên - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/tinh-xa-ngoc-giang | `200` | `Tịnh Xá Ngọc Giang - An Giang \| Deep Culture` | `Monastère bouddhiste Ngọc Giang - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Monastère bouddhiste Ngọc Giang - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | `200` | `Wat Kal Bo Pruk (Chùa Ba Thê) - An Giang \| Deep Culture` | `Wat Kal Bo Pruk (Pagode Ba Thê) - An Giang \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Wat Kal Bo Pruk (Pagode Ba Thê) - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/bac-dien-va-nhung-trang-sach-cu-tren-pho-hoang-hoa-tham | `200` | `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - To…` | `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - To…` | Title VN: Có; Text VN lọt (21 đoạn): `Bác Điền và những trang sách cũ trên phố Hoàng Hoa Thám - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | `200` | `Bánh đa cua Hải Phòng – sắc đỏ đậm đà của đất Cảng - Hải Phò…` | `Bánh đa cua Hải Phòng – sắc đỏ đậm đà của đất Cảng - Hai Pho…` | Title VN: Có; Text VN lọt (16 đoạn): `Bánh đa cua Hải Phòng – sắc đỏ đậm đà của đất Cảng - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/banh-dau-xanh-hai-duong-vi-ngot-xu-dong-ben-chen-tra | `200` | `Bánh đậu xanh Hải Dương – vị ngọt xứ Đông bên chén trà - Hải…` | `Bánh đậu xanh Hải Dương – vị ngọt xứ Đông bên chén trà - Hai…` | Title VN: Có; Text VN lọt (17 đoạn): `Bánh đậu xanh Hải Dương – vị ngọt xứ Đông bên chén trà - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/bun-bo-hue-tinh-hoa-am-thuc-dat-co-do | `200` | `Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Huế \| Deep Cultur…` | `Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Hué \| Deep Cultur…` | Title VN: Có; Text VN lọt (20 đoạn): `Bún bò Huế - Tinh hoa ẩm thực đất cố đô - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | `200` | `Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Đắk …` | `Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Dak …` | Title VN: Có; Text VN lọt (30 đoạn): `Bún Đỏ Buôn Ma Thuột - Sắc Ấm Của Phố Núi Lúc Lên Đèn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ca-hue-net-thanh-tao-trong-tieng-dan-giong-ca-dat-co-do | `200` | `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - …` | `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - …` | Title VN: Có; Text VN lọt (18 đoạn): `Ca Huế: Nét thanh tao trong tiếng đàn, giọng ca đất cố đô - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ca-tru-nghe-thuat-hat-tho-dac-sac-cua-nguoi-viet | `200` | `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Toàn quố…` | `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Tout le …` | Title VN: Có; Text VN lọt (13 đoạn): `Ca trù: Nghệ thuật hát thơ đặc sắc của người Việt - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cai-luong-san-khau-ke-chuyen-doi-bang-cau-vong-co | `200` | `Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Toàn qu…` | `Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Tout le…` | Title VN: Có; Text VN lọt (22 đoạn): `Cải lương: Sân khấu kể chuyện đời bằng câu vọng cổ - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/banh-cuon-canh-cao-bang-huong-vi-am-nong-cua-mien-non-nuoc | `200` | `BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC…` | `BÁNH CUỐN CANH CAO BẰNG - HƯƠNG VỊ ẤM NỒNG CỦA MIỀN NON NƯỚC…` | Title VN: Không; Text VN lọt (23 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/bao-tang-tinh-cao-bang | `200` | `Bảo Tàng Tỉnh Cao Bằng - Cao Bằng \| Deep Culture` | `Musée de la province de Cao Bằng - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Musée de la province de Cao Bằng - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/chua-pho-cu | `200` | `Chùa Phố Cũ - Cao Bằng \| Deep Culture` | `Pagode de la Vieille Rue - Cao Bang \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/den-ky-sam | `200` | `Đền Kỳ Sầm - Cao Bằng \| Deep Culture` | `Temple de Kỳ Sầm - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple de Kỳ Sầm - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/den-mau-ngoc-thanh | `200` | `Đền Mẫu Ngọc Thanh - Cao Bằng \| Deep Culture` | `Temple Mẫu Ngọc Thanh - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple Mẫu Ngọc Thanh - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/di-tich-tham-sat-tong-chup | `200` | `Di tích thảm sát Tổng Chúp - Cao Bằng \| Deep Culture` | `Site du massacre de Tổng Chúp - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Site du massacre de Tổng Chúp - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/dia-diem-luu-niem-dong-chi-hoang-dinh-giong | `200` | `Địa điểm lưu niệm đồng chí Hoàng Đình Giong - Cao Bằng \| De…` | `Site commémoratif du camarade Hoàng Đình Giong - Cao Bang \|…` | Title VN: Có; Text VN lọt (18 đoạn): `Site commémoratif du camarade Hoàng Đình Giong - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/khu-di-tich-lich-su-nam-lin | `200` | `Khu di tích lịch sử Nặm Lìn - Cao Bằng \| Deep Culture` | `Site historique de Nặm Lìn - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Site historique de Nặm Lìn - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/lang-huong-phia-thap | `200` | `Làng hương Phia Thắp - Cao Bằng \| Deep Culture` | `Village d'encens de Phia Thắp - Cao Bang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Village d'encens de Phia Thắp - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/lang-lam-giay-ban-dia-tren | `200` | `Làng Làm Giấy Bản Dìa Trên - Cao Bằng \| Deep Culture` | `Village de fabrication de papier bản Dìa Trên - Cao Bang \| …` | Title VN: Có; Text VN lọt (19 đoạn): `Village de fabrication de papier bản Dìa Trên - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/lang-nghe-lam-ngoi-dat-nung-lung-ri | `200` | `Làng nghề làm ngói đất nung Lũng Rì - Cao Bằng \| Deep Cultu…` | `Village artisanal de tuiles en terre cuite de Lũng Rì - Cao …` | Title VN: Có; Text VN lọt (17 đoạn): `Village artisanal de tuiles en terre cuite de Lũng Rì - Cao Bang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cao-bang/lang-nghe-ren-phuc-sen | `200` | `Làng nghề rèn Phúc Sen - Cao Bằng \| Deep Culture` | `Village artisanal de forge de Phúc Sen - Cao Bang \| Deep Cu…` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/cha-muc-ha-long-tieng-chay-gia-nen-huong-vi-vung-bien-quang-ninh | `200` | `Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quản…` | `Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quản…` | Title VN: Có; Text VN lọt (23 đoạn): `Chả mực Hạ Long – tiếng chày giã nên hương vị vùng biển Quảng Ninh - Quang Ninh \| Deep Cu…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | `200` | `Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hà Nội \|…` | `Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hanoï \| …` | Title VN: Có; Text VN lọt (23 đoạn): `Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/com-tu-le-yen-bai-huong-nep-non-duoi-chan-deo-khau-pha | `200` | `Cốm Tú Lệ Yên Bái - Hương Nếp Non Dưới Chân Đèo Khau Phạ - L…` | `Cốm Tú Lệ Yên Bái - Hương Nếp Non Dưới Chân Đèo Khau Phạ - L…` | Title VN: Có; Text VN lọt (28 đoạn): `Cốm Tú Lệ Yên Bái - Hương Nếp Non Dưới Chân Đèo Khau Phạ - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/bao-tang-ho-chi-minh | `200` | `Bảo tàng Hồ Chí Minh - Đà Nẵng \| Deep Culture` | `Musée Hô Chi Minh - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Musée Hô Chi Minh - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/bao-tang-my-thuat-da-nang | `200` | `Bảo tàng Mỹ thuật Đà Nẵng - Đà Nẵng \| Deep Culture` | `Musée des Beaux-Arts de Đà Nẵng - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Musée des Beaux-Arts de Đà Nẵng - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-bat-nha | `200` | `Chùa Bát Nhã - Đà Nẵng \| Deep Culture` | `Pagode Bát Nhã - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Bát Nhã - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-linh-ung-bai-but | `200` | `Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture` | `Pagode Linh Ứng - Bãi Bụt - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Linh Ứng - Bãi Bụt - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-linh-ung-ngu-hanh-son | `200` | `Chùa Linh Ứng - Ngũ Hành Sơn - Đà Nẵng \| Deep Culture` | `Pagode Linh Ứng - Monts des Cinq Éléments - Da Nang \| Deep …` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-my-khe | `200` | `Chùa Mỹ Khê - Đà Nẵng \| Deep Culture` | `Pagode Mỹ Khê - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Mỹ Khê - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-nam-hai | `200` | `Chùa Nam Hải - Đà Nẵng \| Deep Culture` | `Pagode Nam Hai - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-nam-son | `200` | `Chùa Nam Sơn - Đà Nẵng \| Deep Culture` | `Pagode Nam Sơn - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Nam Sơn - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-phap-bao | `200` | `Chùa Pháp Bảo - Đà Nẵng \| Deep Culture` | `Pagode Pháp Bảo - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Pháp Bảo - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-phap-lam | `200` | `Chùa Pháp Lâm - Đà Nẵng \| Deep Culture` | `Pagode Pháp Lâm - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Pháp Lâm - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-pho-da | `200` | `Chùa Phổ Đà - Đà Nẵng \| Deep Culture` | `Pagode Phổ Đà - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Phổ Đà - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-pho-quang | `200` | `Chùa Phổ Quang - Đà Nẵng \| Deep Culture` | `Pagode Phổ Quang - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phổ Quang - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-phuoc-lam | `200` | `Chùa Phước Lâm - Đà Nẵng \| Deep Culture` | `Pagode Phước Lâm - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phước Lâm - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-quan-the-am | `200` | `Chùa Quán Thế Âm - Đà Nẵng \| Deep Culture` | `Pagode Quán Thế Âm - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Quán Thế Âm - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-quang-minh | `200` | `Chùa Quang Minh - Đà Nẵng \| Deep Culture` | `Pagode Quang Minh - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-tam-thai | `200` | `Chùa Tam Thai - Đà Nẵng \| Deep Culture` | `Pagode Tam Thai - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-thai-son | `200` | `Chùa Thái Sơn - Đà Nẵng \| Deep Culture` | `Pagode Thái Sơn - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Thái Sơn - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-tu-tam | `200` | `Chùa Từ Tâm - Đà Nẵng \| Deep Culture` | `Pagode Từ Tâm - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Từ Tâm - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/dong-quan-am | `200` | `Động Quan Âm - Đà Nẵng \| Deep Culture` | `Grotte de Quan Âm - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/hoi-quan-hai-nam | `200` | `Hội quán Hải Nam - Đà Nẵng \| Deep Culture` | `Maison communale de Hainan - Da Nang \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/hoi-quan-phuoc-kien | `200` | `Hội quán Phước Kiến - Đà Nẵng \| Deep Culture` | `Maison de réunion de Phước Kiến - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Maison de réunion de Phước Kiến - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/nguoiii-co-tu-nhung-dau-an-van-hoa-giua-dai-ngan-truong-son | `HTTP 308` | `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Đà N…` | `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Da N…` | Title VN: Có; Text VN lọt (1 đoạn): `Người Cơ Tu - Dấu ấn văn hóa giữa đại ngàn Trường Sơn - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/pho-co-hoi-an | `200` | `Phố cổ Hội An - Đà Nẵng \| Deep Culture` | `Vieille ville de Hội An - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Vieille ville de Hội An - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/thien-vien-bo-de | `200` | `Thiền Viện Bồ Đề - Đà Nẵng \| Deep Culture` | `Thiền Viện Bồ Đề - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Thiền Viện Bồ Đề - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/tinh-xa-ngoc-cam | `200` | `Tịnh Xá Ngọc Cẩm - Đà Nẵng \| Deep Culture` | `Monastère bouddhiste Ngọc Cẩm - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Monastère bouddhiste Ngọc Cẩm - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/to-dinh-van-duc | `200` | `Tổ đình Vạn Đức - Đà Nẵng \| Deep Culture` | `Pagode ancestrale Vạn Đức - Da Nang \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode ancestrale Vạn Đức - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/bao-tang-phu-yen | `200` | `Bảo tàng Phú Yên - Đắk Lắk \| Deep Culture` | `Musée de Phú Yên - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Musée de Phú Yên - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-bao-lam | `200` | `Chùa Bảo Lâm - Đắk Lắk \| Deep Culture` | `Pagode Bảo Lâm - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Pagode Bảo Lâm - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-bao-tinh | `200` | `Chùa Bảo Tịnh - Đắk Lắk \| Deep Culture` | `Pagode Bảo Tịnh - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Pagode Bảo Tịnh - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-canh-phuoc | `200` | `Chùa Cảnh Phước - Đắk Lắk \| Deep Culture` | `Pagode Cảnh Phước - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Cảnh Phước - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-co-lam-hoi-ton | `200` | `Chùa Cổ Lâm Hội Tôn - Đắk Lắk \| Deep Culture` | `Pagode Cổ Lâm Hội Tôn - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Pagode Cổ Lâm Hội Tôn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-hoa-son | `200` | `Chùa Hòa Sơn - Đắk Lắk \| Deep Culture` | `Pagode Hòa Sơn - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Hòa Sơn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-huong-tich | `200` | `Chùa Hương Tích - Đắk Lắk \| Deep Culture` | `Pagode Hương Tích - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Hương Tích - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-khanh-son | `200` | `Chùa Khánh Sơn - Đắk Lắk \| Deep Culture` | `Pagode Khánh Sơn - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Khánh Sơn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-long-thanh | `200` | `Chùa Long Thạnh - Đắk Lắk \| Deep Culture` | `Pagode Long Thạnh - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Long Thạnh - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-nghia-phu | `200` | `Chùa Nghĩa Phú - Đắk Lắk \| Deep Culture` | `Pagode Nghĩa Phú - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Nghĩa Phú - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-phuoc-quang | `200` | `Chùa Phước Quang - Đắk Lắk \| Deep Culture` | `Pagode Phước Quang - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Phước Quang - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-tan-binh | `200` | `Chùa Tân Bình - Đắk Lắk \| Deep Culture` | `Pagode Tân Bình - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Tân Bình - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đắk Lắk \| Deep Culture` | `Pagode Thanh Lương - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Thanh Lương - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-thien-hung-chua-cat | `200` | `Chùa Thiên Hưng (Chùa Cát) - Đắk Lắk \| Deep Culture` | `Pagode Thiên Hưng (Pagode Cát) - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Thiên Hưng (Pagode Cát) - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-trieu-ton | `200` | `Chùa Triều Tôn - Đắk Lắk \| Deep Culture` | `Pagode Triều Tôn - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Pagode Triều Tôn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-tu-quang | `200` | `Chùa Từ Quang - Đắk Lắk \| Deep Culture` | `Pagode Từ Quang - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Từ Quang - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/chua-xuan-van | `200` | `Chùa Xuân Vân - Đắk Lắk \| Deep Culture` | `Pagode Xuân Vân - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (13 đoạn): `Pagode Xuân Vân - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/den-tho-luong-van-chanh | `200` | `Đền thờ Lương Văn Chánh - Đắk Lắk \| Deep Culture` | `Temple de Lương Văn Chánh - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Temple de Lương Văn Chánh - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/ho-son-co-tu | `200` | `Hồ Sơn Cổ Tự - Đắk Lắk \| Deep Culture` | `Pagode ancienne Hồ Sơn - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode ancienne Hồ Sơn - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/nha-tho-mang-lang | `200` | `Nhà thờ Mằng Lăng - Đắk Lắk \| Deep Culture` | `Église de Mằng Lăng - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Église de Mằng Lăng - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dak-lak/thien-vien-truc-lam-phu-yen | `200` | `Thiền viện Trúc Lâm Phú Yên - Đắk Lắk \| Deep Culture` | `Thiền viện Trúc Lâm Phú Yên - Dak Lak \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Thiền viện Trúc Lâm Phú Yên - Dak Lak \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-quan-ho-bac-ninh-loi-hat-doi-dap-cua-vung-kinh-bac | `200` | `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc -…` | `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc -…` | Title VN: Có; Text VN lọt (21 đoạn): `Dân ca quan họ Bắc Ninh: Lối hát đối đáp của vùng Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-quan-ho-bac-ninh-tieng-hat-giao-duyen-lam-nen-hon-cot-kinh-bac | `HTTP 307` | `Dân ca Quan họ Bắc Ninh - Tiếng hát giao duyên làm nên hồn c…` | `Thèmes culturels du Vietnam \| Deep Culture` | Title VN: Không; Text VN lọt (0 đoạn): `` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-ca-vi-giam-nghe-tinh-net-duyen-trong-loi-hat-dan-gian | `200` | `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian …` | `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian …` | Title VN: Có; Text VN lọt (23 đoạn): `Dân ca ví, giặm Nghệ Tĩnh: Nét duyên trong lời hát dân gian - Ha Tinh, Nghe An \| Deep Cul…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-chut-gin-giu-ban-sac-van-hoa-giua-dai-ngan-truong-son | `200` | `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường …` | `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường …` | Title VN: Có; Text VN lọt (57 đoạn): `Dân tộc Chứt - gìn giữ bản sắc văn hóa giữa đại ngàn Trường Sơn - Ha Tinh, Quang Tri \| De…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-e-de-nhung-con-thuyen-go-dai-neo-giua-dai-ngan-tay-nguyen | `200` | `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây…` | `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây…` | Title VN: Có; Text VN lọt (33 đoạn): `Dân tộc Ê Đê - Những con thuyền gỗ dài neo giữa đại ngàn Tây Nguyên - Tout le pays \| Deep…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-kinh-dau-an-van-hoa-tu-lang-que-viet | `200` | `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Toàn quốc \…` | `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Tout le pay…` | Title VN: Có; Text VN lọt (40 đoạn): `Dân tộc Kinh – Dấu ấn văn hóa từ làng quê Việt - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-la-ha-ban-sac-van-hoa-giua-dai-ngan-tay-bac | `200` | `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Sơn …` | `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Son …` | Title VN: Có; Text VN lọt (37 đoạn): `DÂN TỘC LA HA – BẢN SẮC VĂN HÓA GIỮA ĐẠI NGÀN TÂY BẮC - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-lao-sac-mau-van-hoa-ben-dong-suoi-tay-bac | `200` | `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Toàn q…` | `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Tout l…` | Title VN: Có; Text VN lọt (24 đoạn): `Dân tộc Lào – Sắc màu văn hóa bên dòng suối Tây Bắc - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dan-toc-muong-net-van-hoa-dac-sac-giua-vung-trung-du-va-mien-nui-bac-bo | `200` | `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MI…` | `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MI…` | Title VN: Có; Text VN lọt (34 đoạn): `DÂN TỘC MƯỜNG - NÉT VĂN HÓA ĐẶC SẮC GIỮA VÙNG TRUNG DU VÀ MIỀN NÚI BẮC BỘ - Phu Tho \| Dee…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-che-can | `200` | `Bản Che Căn - Điện Biên \| Deep Culture` | `Bản Che Căn - Dien Bien \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Bản Che Căn - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-long | `200` | `Bản Lồng - Điện Biên \| Deep Culture` | `Bản Lồng - Dien Bien \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Bản Lồng - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-men | `200` | `Bản Mển - Điện Biên \| Deep Culture` | `Bản Mển - Dien Bien \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Bản Mển - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-van-hoa-du-lich-phieng-loi | `200` | `Bản Văn hóa Du lịch Phiêng Lơi - Điện Biên \| Deep Culture` | `Village culturel et touristique de Phiêng Lơi - Dien Bien \|…` | Title VN: Có; Text VN lọt (19 đoạn): `Village culturel et touristique de Phiêng Lơi - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/bao-tang-chien-thang | `200` | `Bảo tàng Chiến thắng - Điện Biên \| Deep Culture` | `Musée de la Victoire - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/chua-linh-quang | `200` | `Chùa Linh Quang - Điện Biên \| Deep Culture` | `Pagode Linh Quang - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/chua-linh-son | `200` | `Chùa Linh Sơn - Điện Biên \| Deep Culture` | `Pagode Linh Sơn - Dien Bien \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Pagode Linh Sơn - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/den-hoang-cong-chat | `200` | `Đền Hoàng Công Chất - Điện Biên \| Deep Culture` | `Temple Hoàng Công Chất - Dien Bien \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple Hoàng Công Chất - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/den-tho-liet-si-tai-chien-truong-dien-bien-phu | `200` | `Đền thờ Liệt sĩ tại Chiến trường Điện Biên Phủ - Điện Biên \…` | `Temple des Martyrs sur le champ de bataille de Điện Biên Phủ…` | Title VN: Có; Text VN lọt (16 đoạn): `Temple des Martyrs sur le champ de bataille de Điện Biên Phủ - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-a1 | `200` | `Đồi A1 - Điện Biên \| Deep Culture` | `Colline A1 - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-d1 | `200` | `Đồi D1 - Điện Biên \| Deep Culture` | `Colline D1 - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/doi-him-lam | `200` | `Đồi Him Lam - Điện Biên \| Deep Culture` | `Colline Him Lam - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ham-chi-huy-tap-doan-cu-diem-dien-bien-phu | `200` | `Hầm chỉ huy Tập đoàn cứ điểm Điện Biên Phủ - Điện Biên \| De…` | `Bunker de commandement du camp retranché de Diên Biên Phu - …` | Title VN: Có; Text VN lọt (17 đoạn): `Bunker de commandement du camp retranché de Diên Biên Phu - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/khu-tuong-niem-chu-tich-ho-chi-minh-doi-e1-e2 | `200` | `Khu Tưởng niệm Chủ tịch Hồ Chí Minh Đồi E1, E2 - Điện Biên \…` | `Mémorial du Président Hô Chi Minh, collines E1 et E2 - Dien …` | Title VN: Có; Text VN lọt (17 đoạn): `Mémorial du Président Hô Chi Minh, collines E1 et E2 - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/nghia-trang-liet-si | `200` | `Nghĩa trang Liệt sĩ - Điện Biên \| Deep Culture` | `Cimetière des Martyrs - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/so-chi-huy-chien-dich-dien-bien-phu | `200` | `Sở chỉ huy Chiến dịch Điện Biên Phủ - Điện Biên \| Deep Cult…` | `Quartier général de la campagne de Diên Biên Phu - Dien Bien…` | Title VN: Có; Text VN lọt (16 đoạn): `Quartier général de la campagne de Diên Biên Phu - Dien Bien \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/thanh-ban-phu | `200` | `Thành Bản Phủ - Điện Biên \| Deep Culture` | `Citadelle de Ban Phu - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tran-dia-phao-105mm | `200` | `Trận địa Pháo 105mm - Điện Biên \| Deep Culture` | `Position d'artillerie de 105 mm - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/trung-tam-de-khang-him-lam | `200` | `Trung tâm Đề kháng Him Lam - Điện Biên \| Deep Culture` | `Centre de résistance Him Lam - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tuong-dai-keo-phao | `200` | `Tượng đài Kéo Pháo - Điện Biên \| Deep Culture` | `Monument du Traction de Canon - Dien Bien \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dieu-xoe-duoi-mua-ban-trang-net-duyen-ben-bi-cua-nguoi-thai | `200` | `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thá…` | `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thá…` | Title VN: Có; Text VN lọt (30 đoạn): `Điệu xòe dưới mùa ban trắng - Nét duyên bền bỉ của người Thái - Tout le pays \| Deep Cultu…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-buu-duc | `200` | `Chùa Bửu Đức - Đồng Nai \| Deep Culture` | `Pagode Bửu Đức - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Bửu Đức - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-co-dam | `200` | `Chùa Cồ Đàm - Đồng Nai \| Deep Culture` | `Pagode Cồ Đàm - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Cồ Đàm - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-dai-giac | `200` | `Chùa Đại Giác - Đồng Nai \| Deep Culture` | `Pagode Đại Giác - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Đại Giác - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-dai-phuoc | `200` | `Chùa Đại Phước - Đồng Nai \| Deep Culture` | `Pagode Đại Phước - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Đại Phước - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | `200` | `Chùa Ông - Thất Phủ Cổ Miếu - Đồng Nai \| Deep Culture` | `Pagode Ông - Ancien Sanctuaire des Sept Préfectures - Dong N…` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phap-bao | `200` | `Chùa Pháp Bảo - Đồng Nai \| Deep Culture` | `Pagode Pháp Bảo - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Pháp Bảo - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phap-hoa-long-thanh | `200` | `Chùa Pháp Hoa Long Thành - Đồng Nai \| Deep Culture` | `Pagode Pháp Hoa Long Thành - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (20 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phuc-lam | `200` | `Chùa Phúc Lâm - Đồng Nai \| Deep Culture` | `Pagode Phúc Lâm - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Phúc Lâm - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-quoc-an-khai-tuong | `200` | `Chùa Quốc Ân Khải Tường - Đồng Nai \| Deep Culture` | `Pagode Quốc Ân Khải Tường - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Pagode Quốc Ân Khải Tường - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đồng Nai \| Deep Culture` | `Pagode Thanh Lương - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Thanh Lương - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-tinh-nghiem | `200` | `Chùa Tịnh Nghiêm - Đồng Nai \| Deep Culture` | `Pagode Tịnh Nghiêm - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Tịnh Nghiêm - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-vien-giac | `200` | `Chùa Viên Giác - Đồng Nai \| Deep Culture` | `Pagode Viên Giác - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Viên Giác - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/den-tho-nguyen-huu-canh | `200` | `Đền thờ Nguyễn Hữu Cảnh - Đồng Nai \| Deep Culture` | `Temple de Nguyễn Hữu Cảnh - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Temple de Nguyễn Hữu Cảnh - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/hien-lam-son-tu | `200` | `Hiển Lâm Sơn Tự - Đồng Nai \| Deep Culture` | `Pagode Hiển Lâm Sơn - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Hiển Lâm Sơn - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/hoang-an-co-tu | `200` | `Hoàng Ân Cổ Tự - Đồng Nai \| Deep Culture` | `Pagode ancienne de Hoàng Ân - Dong Nai \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/khu-di-tich-lich-su-dinh-tan-lan | `200` | `Khu di tích lịch sử Đình Tân Lân - Đồng Nai \| Deep Culture` | `Site historique de la Maison communale de Tân Lân - Dong Nai…` | Title VN: Có; Text VN lọt (22 đoạn): `Site historique de la Maison communale de Tân Lân - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | `200` | `Nhà thờ Giáo xứ Đông Vinh - Đồng Nai \| Deep Culture` | `Église de la paroisse de Dong Vinh - Dong Nai \| Deep Cultur…` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/thien-vien-truc-lam-tri-duc | `200` | `Thiền viện Trúc Lâm Trí Đức - Đồng Nai \| Deep Culture` | `Thiền viện Trúc Lâm Trí Đức - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Thiền viện Trúc Lâm Trí Đức - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/tinh-xa-ngoc-dang | `200` | `Tịnh xá Ngọc Đăng - Đồng Nai \| Deep Culture` | `Monastère bouddhiste Ngọc Đăng - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Monastère bouddhiste Ngọc Đăng - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/to-dinh-long-thien | `200` | `Tổ đình Long Thiền - Đồng Nai \| Deep Culture` | `Tổ đình Long Thiền - Dong Nai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Tổ đình Long Thiền - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/van-mieu-tran-bien | `200` | `Văn Miếu Trấn Biên - Đồng Nai \| Deep Culture` | `Temple de la Littérature de Trấn Biên - Dong Nai \| Deep Cul…` | Title VN: Có; Text VN lọt (22 đoạn): `Temple de la Littérature de Trấn Biên - Dong Nai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/buu-lam-co-tu | `200` | `Bửu Lâm Cổ Tự - Đồng Tháp \| Deep Culture` | `Pagode Bửu Lâm - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bửu Lâm - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-buu-lam-chua-to | `200` | `Chùa Bửu Lâm - Chùa Tổ - Đồng Tháp \| Deep Culture` | `Pagode Bửu Lâm - Pagode Tổ - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bửu Lâm - Pagode Tổ - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-hoa-long | `200` | `Chùa Hòa Long - Đồng Tháp \| Deep Culture` | `Pagode Hòa Long - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-hung-thien | `200` | `Chùa Hưng Thiền - Đồng Tháp \| Deep Culture` | `Pagode Hưng Thiền - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Hưng Thiền - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-huong-sa-dec | `200` | `Chùa Hương Sa Đéc - Đồng Tháp \| Deep Culture` | `Pagode Hương Sa Đéc - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Hương Sa Đéc - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-lien-hoa | `200` | `Chùa Liên Hoa - Đồng Tháp \| Deep Culture` | `Pagode Liên Hoa - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Liên Hoa - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-linh-quang | `200` | `Chùa Linh Quang - Đồng Tháp \| Deep Culture` | `Pagode Linh Quang - Dong Thap \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-phat-an | `200` | `Chùa Phật Ân - Đồng Tháp \| Deep Culture` | `Pagode Phật Ân - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Phật Ân - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-sac-tu-linh-thuu | `200` | `Chùa Sắc Tứ Linh Thứu - Đồng Tháp \| Deep Culture` | `Pagode Sắc Tứ Linh Thứu - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Sắc Tứ Linh Thứu - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-sac-tu-long-an | `200` | `Chùa Sắc Tứ Long An - Đồng Tháp \| Deep Culture` | `Pagode Sắc Tứ Long An - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Sắc Tứ Long An - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-thanh-luong | `200` | `Chùa Thanh Lương - Đồng Tháp \| Deep Culture` | `Pagode Thanh Lương - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Thanh Lương - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-vinh-trang | `200` | `Chùa Vĩnh Tràng - Đồng Tháp \| Deep Culture` | `Pagode Vĩnh Tràng - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Vĩnh Tràng - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/di-tich-lich-su-rach-gam-xoai-mut | `200` | `Di tích lịch sử Rạch Gầm - Xoài Mút - Đồng Tháp \| Deep Cult…` | `Site historique de Rạch Gầm - Xoài Mút - Dong Thap \| Deep C…` | Title VN: Có; Text VN lọt (21 đoạn): `Site historique de Rạch Gầm - Xoài Mút - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | `200` | `Khu Di tích Chiến thắng Ấp Bắc - Đồng Tháp \| Deep Culture` | `Site historique de la victoire d'Ấp Bắc - Dong Thap \| Deep …` | Title VN: Có; Text VN lọt (18 đoạn): `Site historique de la victoire d'Ấp Bắc - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/khu-tuong-niem-nguyen-sinh-sac | `200` | `Khu tưởng niệm Nguyễn Sinh Sắc - Đồng Tháp \| Deep Culture` | `Mémorial Nguyễn Sinh Sắc - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Mémorial Nguyễn Sinh Sắc - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/kien-an-cung | `200` | `Kiến An Cung - Đồng Tháp \| Deep Culture` | `Kiến An Cung - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Kiến An Cung - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/linh-son-co-tu | `200` | `Linh Sơn Cổ Tự - Đồng Tháp \| Deep Culture` | `Pagode Linh Sơn - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Linh Sơn - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/nha-tho-duc-me-vo-nhiem-nguyen-toi | `200` | `Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội - Đồng Tháp \| Deep Cultu…` | `Cathédrale Notre-Dame de l'Immaculée Conception - Dong Thap …` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/phap-bao-tu-theravada | `200` | `Pháp Bảo Tự - Theravāda - Đồng Tháp \| Deep Culture` | `Pháp Bảo Tự - Theravāda - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pháp Bảo Tự - Theravāda - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/thien-vien-truc-lam-chanh-giac | `200` | `Thiền viện Trúc Lâm Chánh Giác - Đồng Tháp \| Deep Culture` | `Thiền viện Trúc Lâm Chánh Giác - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Thiền viện Trúc Lâm Chánh Giác - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/to-dinh-phuoc-lam | `200` | `Tổ đình Phước Lâm - Đồng Tháp \| Deep Culture` | `Tổ đình Phước Lâm - Dong Thap \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Tổ đình Phước Lâm - Dong Thap \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/du-ke-nghe-thuat-san-khau-kich-hat-cua-nguoi-khmer-nam-bo | `200` | `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ -…` | `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ -…` | Title VN: Có; Text VN lọt (28 đoạn): `Dù kê: Nghệ thuật sân khấu kịch hát của người Khmer Nam Bộ - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/duc-dong-van-diem-tinh-hoa-nghe-co-900-nam-dat-thanh-nam | `200` | `Đúc đồng Vạn Điểm - tinh hoa nghề cổ 900 năm đất Thành Nam -…` | `Đúc đồng Vạn Điểm - tinh hoa nghề cổ 900 năm đất Thành Nam -…` | Title VN: Có; Text VN lọt (22 đoạn): `Đúc đồng Vạn Điểm - tinh hoa nghề cổ 900 năm đất Thành Nam - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gap-go-ba-mien-huong-vi-trong-hanh-trinh-kham-pha-van-hoa-am-thuc-ninh-binh | `200` | `Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm…` | `Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm…` | Title VN: Có; Text VN lọt (21 đoạn): `Gặp gỡ ba miền hương vị trong hành trình khám phá văn hoá ẩm thực Ninh Bình - Ninh Binh \|…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/bao-tang-gia-lai | `200` | `Bảo tàng Gia Lai - Gia Lai \| Deep Culture` | `Musée de Gia Lai - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/bao-tang-quang-trung | `200` | `Bảo tàng Quang Trung - Gia Lai \| Deep Culture` | `Musée Quang Trung - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-bich-nam | `200` | `Chùa Bích Nam - Gia Lai \| Deep Culture` | `Pagode Bích Nam - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-giac-hai | `200` | `Chùa Giác Hải - Gia Lai \| Deep Culture` | `Pagode Giác Hải - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Giác Hải - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-hien-nam | `200` | `Chùa Hiển Nam - Gia Lai \| Deep Culture` | `Pagode Hiển Nam - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Hiển Nam - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-huong-mai | `200` | `Chùa Hương Mai - Gia Lai \| Deep Culture` | `Pagode Hương Mai - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Hương Mai - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-linh-son | `200` | `Chùa Linh Sơn - Gia Lai \| Deep Culture` | `Pagode Linh Sơn - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Linh Sơn - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-long-khanh | `200` | `Chùa Long Khánh - Gia Lai \| Deep Culture` | `Pagode Long Khánh - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-long-phuoc | `200` | `Chùa Long Phước - Gia Lai \| Deep Culture` | `Pagode Long Phước - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Long Phước - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-minh-tinh | `200` | `Chùa Minh Tịnh - Gia Lai \| Deep Culture` | `Pagode Minh Tịnh - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Minh Tịnh - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-nguyen-hue | `200` | `Chùa Nguyễn Huệ - Gia Lai \| Deep Culture` | `Pagode Nguyễn Huệ - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Nguyễn Huệ - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-ong-nhieu | `200` | `Chùa Ông Nhiêu - Gia Lai \| Deep Culture` | `Pagode Ông Nhiêu - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Ông Nhiêu - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-ong-nui-linh-phong-thien-tu | `200` | `Chùa Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Culture` | `Pagode Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Cultu…` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Ông Núi (Linh Phong Thiền Tự) - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-pho-minh | `200` | `Chùa Phổ Minh - Gia Lai \| Deep Culture` | `Pagode Phổ Minh - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Phổ Minh - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-phuoc-sa | `200` | `Chùa Phước Sa - Gia Lai \| Deep Culture` | `Pagode Phước Sa - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Phước Sa - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-tam-an | `200` | `Chùa Tâm Ấn - Gia Lai \| Deep Culture` | `Pagode Tâm Ấn - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Tâm Ấn - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-thap-thap | `200` | `Chùa Thập Tháp - Gia Lai \| Deep Culture` | `Pagode Thập Tháp - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Thập Tháp - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-thien-hung | `200` | `Chùa Thiên Hưng - Gia Lai \| Deep Culture` | `Pagode Thiên Hưng - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Thiên Hưng - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-tinh-quang | `200` | `Chùa Tịnh Quang - Gia Lai \| Deep Culture` | `Pagode Tịnh Quang - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Tịnh Quang - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-van-son | `200` | `Chùa Vân Sơn - Gia Lai \| Deep Culture` | `Pagode Vân Sơn - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Vân Sơn - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/mo-thi-si-han-mac-tu | `200` | `Mộ thi sĩ Hàn Mặc Tử - Gia Lai \| Deep Culture` | `Tombe du poète Hàn Mặc Tử - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Tombe du poète Hàn Mặc Tử - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/nha-tho-long-song | `200` | `Nhà thờ Lòng Sông - Gia Lai \| Deep Culture` | `Église de Lòng Sông - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Église de Lòng Sông - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/thap-doi | `200` | `Tháp đôi - Gia Lai \| Deep Culture` | `Tour double - Gia Lai \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/tinh-xa-ngoc-hoa | `200` | `Tịnh Xá Ngọc Hòa - Gia Lai \| Deep Culture` | `Monastère bouddhiste Ngọc Hòa - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Monastère bouddhiste Ngọc Hòa - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/to-dinh-son-long | `200` | `Tổ Đình Sơn Long - Gia Lai \| Deep Culture` | `Tổ đình Sơn Long - Gia Lai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Tổ đình Sơn Long - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gio-to-hung-vuong-huong-ve-coi-nguon-dan-toc-viet-nam | `200` | `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Ph…` | `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Ph…` | Title VN: Có; Text VN lọt (24 đoạn): `Giỗ Tổ Hùng Vương - Hướng về cội nguồn dân tộc Việt Nam - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/giu-lua-lang-nghe-duc-dong-long-thuong | `200` | `Giữ lửa làng nghề đúc đồng Lộng Thượng - Hưng Yên \| Deep Cu…` | `Giữ lửa làng nghề đúc đồng Lộng Thượng - Hung Yen \| Deep Cu…` | Title VN: Có; Text VN lọt (20 đoạn): `Giữ lửa làng nghề đúc đồng Lộng Thượng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | `200` | `Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc…` | `Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc…` | Title VN: Có; Text VN lọt (20 đoạn): `Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/gom-bau-truc-net-doc-dao-trong-nghe-thuat-thu-cong-cua-nguoi-cham | `200` | `Gốm Bàu Trúc - Nét độc đáo trong nghệ thuật thủ công của ngư…` | `La poterie de Bàu Trúc - Une singularité dans l'artisanat de…` | Title VN: Không; Text VN lọt (6 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi-tp-hcm-vao-top-50-thanh-pho-tot-nhat-nam-2026 | `200` | `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Toàn…` | `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Tout…` | Title VN: Có; Text VN lọt (22 đoạn): `Hà Nội, TP.HCM vào top 50 thành phố tốt nhất năm 2026 - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-chu-quyen | `200` | `Chùa Chu Quyến - Hà Nội \| Deep Culture` | `Pagode Chu Quyến - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Chu Quyến - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-mot-cot | `200` | `Chùa Một Cột - Hà Nội \| Deep Culture` | `Pagode au Pilier unique - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-quan-su | `200` | `Chùa Quán Sứ - Hà Nội \| Deep Culture` | `Pagode Quán Sứ - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Quán Sứ - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-tay-phuong | `200` | `Chùa Tây Phương - Hà Nội \| Deep Culture` | `Pagode Tây Phương - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Tây Phương - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-thay | `200` | `Chùa Thầy - Hà Nội \| Deep Culture` | `Pagode Thầy - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Thầy - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-bach-ma | `200` | `Đền Bạch Mã - Hà Nội \| Deep Culture` | `Temple Bạch Mã - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Temple Bạch Mã - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-kim-lien | `200` | `Đền Kim Liên - Hà Nội \| Deep Culture` | `Temple Kim Liên - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple Kim Liên - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-quan-thanh | `200` | `Đền Quán Thánh - Hà Nội \| Deep Culture` | `Temple Quán Thánh - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-voi-phuc | `200` | `Đền Voi Phục - Hà Nội \| Deep Culture` | `Temple Voi Phục - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple Voi Phục - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/di-tich-thanh-co-loa | `200` | `Di tích Thành Cổ Loa - Hà Nội \| Deep Culture` | `Site de la Citadelle de Cổ Loa - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Site de la Citadelle de Cổ Loa - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/dinh-tay-dang | `200` | `Đình Tây Đằng - Hà Nội \| Deep Culture` | `Maison communale Tây Đằng - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Maison communale Tây Đằng - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/ho-guom-den-ngoc-son | `200` | `Hồ Gươm - Đền Ngọc Sơn - Hà Nội \| Deep Culture` | `Lac Hoan Kiem - Temple Ngoc Son - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/hoang-thanh-thang-long | `200` | `Hoàng thành Thăng Long - Hà Nội \| Deep Culture` | `Cité impériale de Thăng Long - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Cité impériale de Thăng Long - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/khu-di-tich-quoc-gia-dac-biet-den-soc | `200` | `Khu di tích quốc gia đặc biệt Đền Sóc - Hà Nội \| Deep Cultu…` | `Site national spécial de la relique du temple Sóc - Hanoi \|…` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-co-duong-lam | `200` | `Làng cổ Đường Lâm - Hà Nội \| Deep Culture` | `Village ancien de Duong Lam - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-cuu | `200` | `Làng Cựu - Hà Nội \| Deep Culture` | `Làng Cựu - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Làng Cựu - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-dong-ngac | `200` | `Làng Đông Ngạc - Hà Nội \| Deep Culture` | `Village de Đông Ngạc - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Village de Đông Ngạc - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-gom-bat-trang | `200` | `Làng Gốm Bát Tràng - Hà Nội \| Deep Culture` | `Village de céramique de Bát Tràng - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-kham-trai-chuyen-my | `200` | `Làng khảm trai Chuyên Mỹ - Hà Nội \| Deep Culture` | `Village de marqueterie de nacre de Chuyên Mỹ - Hanoi \| Deep…` | Title VN: Có; Text VN lọt (15 đoạn): `Village de marqueterie de nacre de Chuyên Mỹ - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-lua-van-phuc | `200` | `Làng lụa Vạn Phúc - Hà Nội \| Deep Culture` | `Village de soie de Vạn Phúc - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Village de soie de Vạn Phúc - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-roi-nuoc-dao-thuc | `200` | `Làng rối nước Đào Thục - Hà Nội \| Deep Culture` | `Village de marionnettes sur l'eau de Đào Thục - Hanoi \| Dee…` | Title VN: Có; Text VN lọt (15 đoạn): `Village de marionnettes sur l'eau de Đào Thục - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/lang-uoc-le | `200` | `Làng Ước Lễ - Hà Nội \| Deep Culture` | `Village d'Ước Lễ - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Village d'Ước Lễ - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/nha-tho-lon-ha-noi | `200` | `Nhà thờ Lớn Hà Nội - Hà Nội \| Deep Culture` | `Cathédrale Saint-Joseph de Hanoï - Hanoi \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/nha-tu-hoa-lo | `200` | `Nhà tù Hỏa Lò - Hà Nội \| Deep Culture` | `Prison de Hỏa Lò - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Prison de Hỏa Lò - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/qt-ba-dinh-phu-chu-tich-lang-bac | `200` | `QT Ba Đình - Phủ Chủ Tịch - Lăng Bác - Hà Nội \| Deep Cultur…` | `QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô - …` | Title VN: Có; Text VN lọt (21 đoạn): `QT Ba Đình - Palais Présidentiel - Mausolée de l'Oncle Hô - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/thanh-co-son-tay | `200` | `Thành cổ Sơn Tây - Hà Nội \| Deep Culture` | `Citadelle de Sơn Tây - Hanoi \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Citadelle de Sơn Tây - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/van-mieu-quoc-tu-giam | `200` | `Văn miếu Quốc Tử Giám - Hà Nội \| Deep Culture` | `Temple de la Littérature – Quốc Tử Giám - Hanoi \| Deep Cult…` | Title VN: Có; Text VN lọt (16 đoạn): `Temple de la Littérature – Quốc Tử Giám - Hanoi \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-am-dien-quang-tu | `200` | `Chùa Am - Diên Quang Tự - Hà Tĩnh \| Deep Culture` | `Pagode Am - Diên Quang Tự - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Am - Diên Quang Tự - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-cam-son | `200` | `Chùa Cảm Sơn - Hà Tĩnh \| Deep Culture` | `Pagode Cảm Sơn - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Cảm Sơn - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-con-son | `200` | `Chùa Côn Sơn - Hà Tĩnh \| Deep Culture` | `Pagode Côn Sơn - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Côn Sơn - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-da-thach-dong-tu | `200` | `Chùa Đá (Thạch Động Tự) - Hà Tĩnh \| Deep Culture` | `Pagode de Pierre (Thạch Động Tự) - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode de Pierre (Thạch Động Tự) - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-dai-hung | `200` | `Chùa Đại Hùng - Hà Tĩnh \| Deep Culture` | `Pagode Dai Hung - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (12 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-giai-lam | `200` | `Chùa Giai Lam - Hà Tĩnh \| Deep Culture` | `Pagode Giai Lam - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-hang | `200` | `Chùa Hang - Hà Tĩnh \| Deep Culture` | `Pagode Hang - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-kim-lien | `200` | `Chùa Kim Liên - Hà Tĩnh \| Deep Culture` | `Pagode Kim Liên - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Kim Liên - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-kim-quang | `200` | `Chùa Kim Quang - Hà Tĩnh \| Deep Culture` | `Pagode Kim Quang - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-pho-do | `200` | `Chùa Phổ Độ - Hà Tĩnh \| Deep Culture` | `Pagode Phổ Độ - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Phổ Độ - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-phong-phan | `200` | `Chùa Phong Phạn - Hà Tĩnh \| Deep Culture` | `Pagode Phong Phạn - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Phong Phạn - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-qua-ho-nam-quoc-thai-tu | `200` | `Chùa Quả - Hồ Nam Quốc Thái Tự - Hà Tĩnh \| Deep Culture` | `Pagode Quả - Hồ Nam Quốc Thái Tự - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Quả - Hồ Nam Quốc Thái Tự - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-luong | `200` | `Chùa Thanh Lương - Hà Tĩnh \| Deep Culture` | `Pagode Thanh Lương - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Thanh Lương - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-quang | `200` | `Chùa Thanh Quang - Hà Tĩnh \| Deep Culture` | `Pagode Thanh Quang - Ha Tinh \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-tien-lu | `200` | `Chùa Tiên Lữ - Hà Tĩnh \| Deep Culture` | `Pagode Tiên Lữ - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Tiên Lữ - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-trieu-son | `200` | `Chùa Triệu Sơn - Hà Tĩnh \| Deep Culture` | `Pagode Triệu Sơn - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Triệu Sơn - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | `200` | `Đền Cả - Dinh Đô Quan Hoàng Mười - Hà Tĩnh \| Deep Culture` | `Temple Cả - Résidence de Quan Hoàng Mười - Ha Tinh \| Deep C…` | Title VN: Có; Text VN lọt (22 đoạn): `Temple Cả - Résidence de Quan Hoàng Mười - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-cho-cui | `200` | `Đền Chợ Củi - Hà Tĩnh \| Deep Culture` | `Temple de Chợ Củi - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple de Chợ Củi - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/khu-di-tich-dai-thi-hao-nguyen-du | `200` | `Khu di tích Đại thi hào Nguyễn Du - Hà Tĩnh \| Deep Culture` | `Site commémoratif du grand poète Nguyễn Du - Ha Tinh \| Deep…` | Title VN: Có; Text VN lọt (25 đoạn): `Site commémoratif du grand poète Nguyễn Du - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/khu-di-tich-tong-bi-thu-ha-huy-tap | `200` | `Khu di tích Tổng bí thư Hà Huy Tập - Hà Tĩnh \| Deep Culture` | `Site commémoratif du Secrétaire général Hà Huy Tập - Ha Tinh…` | Title VN: Có; Text VN lọt (18 đoạn): `Site commémoratif du Secrétaire général Hà Huy Tập - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/nga-ba-dong-loc | `200` | `Ngã ba Đồng Lộc - Hà Tĩnh \| Deep Culture` | `Carrefour de Đồng Lộc - Ha Tinh \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Carrefour de Đồng Lộc - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/bao-tang-hai-phong | `200` | `Bảo tàng Hải Phòng - Hải Phòng \| Deep Culture` | `Musée de Hai Phong - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-do | `200` | `Chùa Đỏ - Hải Phòng \| Deep Culture` | `Pagode Rouge - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (20 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-du-hang | `200` | `Chùa Dư Hàng - Hải Phòng \| Deep Culture` | `Pagode Dư Hàng - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Dư Hàng - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hai-ninh | `200` | `Chùa Hải Ninh - Hải Phòng \| Deep Culture` | `Pagode Hai Ninh - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hang | `200` | `Chùa Hang - Hải Phòng \| Deep Culture` | `Pagode Hang - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hung-khanh | `200` | `Chùa Hưng Khánh - Hải Phòng \| Deep Culture` | `Pagode Hưng Khánh - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Hưng Khánh - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-nam-hai | `200` | `Chùa Nam Hải - Hải Phòng \| Deep Culture` | `Pagode Nam Hải - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Nam Hải - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-nhan-trai | `200` | `Chùa Nhân Trai - Hải Phòng \| Deep Culture` | `Pagode Nhân Trai - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Nhân Trai - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-pho-chieu | `200` | `Chùa Phổ Chiếu - Hải Phòng \| Deep Culture` | `Pagode Phổ Chiếu - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Phổ Chiếu - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-vinh-dinh | `200` | `Chùa Vĩnh Đình - Hải Phòng \| Deep Culture` | `Pagode Vĩnh Đình - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Vĩnh Đình - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-ba-de | `200` | `Đền Bà Đế - Hải Phòng \| Deep Culture` | `Temple de Bà Đế - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple de Bà Đế - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-chua-mo | `200` | `Đền Chùa Mõ - Hải Phòng \| Deep Culture` | `Temple et Pagode Mõ - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple et Pagode Mõ - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/dinh-hang-kenh | `200` | `Đình Hàng Kênh - Hải Phòng \| Deep Culture` | `Maison communale Hàng Kênh - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Maison communale Hàng Kênh - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/dinh-thu-vua-bao-dai | `200` | `Dinh Thự Vua Bảo Đại - Hải Phòng \| Deep Culture` | `Palais de l'Empereur Bảo Đại - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Palais de l'Empereur Bảo Đại - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/khu-tuong-niem-cac-vua-nha-mac | `200` | `Khu tưởng niệm các Vua nhà Mạc - Hải Phòng \| Deep Culture` | `Mémorial des rois de la dynastie Mạc - Hai Phong \| Deep Cul…` | Title VN: Có; Text VN lọt (20 đoạn): `Mémorial des rois de la dynastie Mạc - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/nha-tho-chinh-toa-hai-phong | `200` | `Nhà thờ Chính tòa Hải Phòng - Hải Phòng \| Deep Culture` | `Cathédrale de Hai Phong - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/thap-tuong-long | `200` | `Tháp Tường Long - Hải Phòng \| Deep Culture` | `Tour Tuong Long - Hai Phong \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/tu-duong-ho-mac | `200` | `Từ đường họ Mạc - Hải Phòng \| Deep Culture` | `Temple ancestral de la famille Mạc - Hai Phong \| Deep Cultu…` | Title VN: Có; Text VN lọt (21 đoạn): `Temple ancestral de la famille Mạc - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/tu-luong-xam | `200` | `Từ Lương Xâm - Hải Phòng \| Deep Culture` | `Từ Lương Xâm - Hai Phong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Từ Lương Xâm - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/van-mieu-mao-dien | `200` | `Văn miếu Mao Điền - Hải Phòng \| Deep Culture` | `Temple de la Littérature de Mao Điền - Hai Phong \| Deep Cul…` | Title VN: Có; Text VN lọt (22 đoạn): `Temple de la Littérature de Mao Điền - Hai Phong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-chau-van-loi-hat-nghi-le-trong-tin-nguong-tho-mau | `200` | `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Toà…` | `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Tou…` | Title VN: Có; Text VN lọt (28 đoạn): `Hát chầu văn: lối hát nghi lễ trong tín ngưỡng thờ Mẫu - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | `200` | `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài -…` | `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài -…` | Title VN: Có; Text VN lọt (18 đoạn): `Hát dô Liệp Tuyết: Lời ca linh thiêng của vùng đất xứ Đoài - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-gheo-phu-tho-loi-giao-duyen-tu-tuc-nuoc-nghia | `200` | `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phú Thọ…` | `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phu Tho…` | Title VN: Có; Text VN lọt (23 đoạn): `Hát ghẹo Phú Thọ: Lối giao duyên từ tục nước nghĩa - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-then-va-dan-tinh-nghe-thuat-dien-xuong-truyen-thong-cua-nguoi-tay-nung-thai | `200` | `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của…` | `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của…` | Title VN: Có; Text VN lọt (18 đoạn): `Hát then và đàn tính: Nghệ thuật diễn xướng truyền thống của người Tày, Nùng, Thái - Tout …` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-trong-quan-loi-hat-doi-dap-cua-dong-bang-bac-bo | `200` | `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Toàn …` | `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Tout …` | Title VN: Có; Text VN lọt (21 đoạn): `Hát trống quân: lối hát đối đáp của đồng bằng Bắc Bộ - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | `200` | `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc…` | `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc…` | Title VN: Có; Text VN lọt (26 đoạn): `Hát xẩm Ninh Bình: Lối hát kể chuyện của người Việt miền Bắc - Tout le pays \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hat-xoan-phu-tho-nghe-thuat-dien-xuong-gan-voi-tin-nguong-tho-hung-vuong | `200` | `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng t…` | `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng t…` | Title VN: Có; Text VN lọt (21 đoạn): `Hát xoan Phú Thọ: Nghệ thuật diễn xướng gắn với tín ngưỡng thờ Hùng Vương - Phu Tho \| Dee…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | `200` | `Bảo tàng Chứng tích Chiến tranh - Hồ Chí Minh \| Deep Cultur…` | `Musée des Vestiges de la Guerre - Ho Chi Minh-Ville \| Deep …` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-lich-su-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Lịch sử Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep…` | `Musée d'Histoire de Hô Chi Minh-Ville - Ho Chi Minh-Ville \|…` | Title VN: Có; Text VN lọt (20 đoạn): `Musée d'Histoire de Hô Chi Minh-Ville - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-my-thuat-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Mỹ thuật Thành phố Hồ Chí Minh - Hồ Chí Minh \| Dee…` | `Musée des Beaux-Arts de Hô Chi Minh-Ville - Ho Chi Minh-Vill…` | Title VN: Có; Text VN lọt (22 đoạn): `Musée des Beaux-Arts de Hô Chi Minh-Ville - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-phu-nu-nam-bo | `200` | `Bảo tàng Phụ nữ Nam Bộ - Hồ Chí Minh \| Deep Culture` | `Musée des Femmes du Nam Bộ - Ho Chi Minh-Ville \| Deep Cultu…` | Title VN: Có; Text VN lọt (16 đoạn): `Musée des Femmes du Nam Bộ - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-thanh-pho-ho-chi-minh | `200` | `Bảo tàng Thành phố Hồ Chí Minh - Hồ Chí Minh \| Deep Culture` | `Musée de la Ville de Hô Chi Minh-Ville - Ho Chi Minh-Ville \…` | Title VN: Có; Text VN lọt (18 đoạn): `Musée de la Ville de Hô Chi Minh-Ville - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-buu-long | `200` | `Chùa Bửu Long - Hồ Chí Minh \| Deep Culture` | `Pagode Bửu Long - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Bửu Long - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-chantarangsay | `200` | `Chùa Chantarangsay - Hồ Chí Minh \| Deep Culture` | `Pagode Chantarangsay - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-dieu-phap | `200` | `Chùa Diệu Pháp - Hồ Chí Minh \| Deep Culture` | `Pagode Diệu Pháp - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Diệu Pháp - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-giac-lam | `200` | `Chùa Giác Lâm - Hồ Chí Minh \| Deep Culture` | `Pagode Giác Lâm - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Giác Lâm - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-hue-nghiem | `200` | `Chùa Huệ Nghiêm - Hồ Chí Minh \| Deep Culture` | `Pagode Huệ Nghiêm - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Huệ Nghiêm - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-ngoc-hoang | `200` | `Chùa Ngọc Hoàng - Hồ Chí Minh \| Deep Culture` | `Pagode Ngọc Hoàng - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Ngọc Hoàng - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-phap-hoa | `200` | `Chùa Pháp Hoa - Hồ Chí Minh \| Deep Culture` | `Pagode Pháp Hoa - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-vinh-nghiem | `200` | `Chùa Vĩnh Nghiêm - Hồ Chí Minh \| Deep Culture` | `Pagode Vĩnh Nghiêm - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Vĩnh Nghiêm - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/chua-xa-loi | `200` | `Chùa Xá Lợi - Hồ Chí Minh \| Deep Culture` | `Pagode Xá Lợi - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Xá Lợi - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/den-tuong-niem-liet-si-ben-duoc | `200` | `Đền Tưởng niệm Liệt sĩ Bến Dược - Hồ Chí Minh \| Deep Cultur…` | `Temple commémoratif des martyrs de Bến Dược - Ho Chi Minh-Vi…` | Title VN: Có; Text VN lọt (20 đoạn): `Temple commémoratif des martyrs de Bến Dược - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/dinh-doc-lap | `200` | `Dinh Độc Lập - Hồ Chí Minh \| Deep Culture` | `Palais de l'Indépendance - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | `200` | `Khu di tích lịch sử Địa đạo Củ Chi - Hồ Chí Minh \| Deep Cul…` | `Site historique des tunnels de Củ Chi - Ho Chi Minh-Ville \|…` | Title VN: Có; Text VN lọt (20 đoạn): `Site historique des tunnels de Củ Chi - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/lang-ong-ba-chieu | `200` | `Lăng Ông Bà Chiểu - Hồ Chí Minh \| Deep Culture` | `Tombeau de Ông Bà Chiểu - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Tombeau de Ông Bà Chiểu - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/mieu-ba-thien-hau-hoi-quan-tue-thanh | `200` | `Miếu Bà Thiên Hậu - Hội quán Tuệ Thành - Hồ Chí Minh \| Deep…` | `Sanctuaire de la Dame Thiên Hậu - Maison de congrégation Tuệ…` | Title VN: Có; Text VN lọt (18 đoạn): `Sanctuaire de la Dame Thiên Hậu - Maison de congrégation Tuệ Thành - Ho Chi Minh-Ville \| …` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/nam-thien-nhat-tru | `200` | `Nam Thiên Nhất Trụ - Hồ Chí Minh \| Deep Culture` | `Nam Thiên Nhất Trụ - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Nam Thiên Nhất Trụ - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/nha-tho-vinh-hoi | `200` | `Nhà thờ Vĩnh Hội - Hồ Chí Minh \| Deep Culture` | `Église Vĩnh Hội - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Église Vĩnh Hội - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/phap-vien-minh-dang-quang | `200` | `Pháp viện Minh Đăng Quang - Hồ Chí Minh \| Deep Culture` | `Pháp viện Minh Đăng Quang - Ho Chi Minh-Ville \| Deep Cultur…` | Title VN: Có; Text VN lọt (20 đoạn): `Pháp viện Minh Đăng Quang - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/to-dinh-buu-thanh | `200` | `Tổ đình Bửu Thạnh - Hồ Chí Minh \| Deep Culture` | `Temple ancestral Bửu Thạnh - Ho Chi Minh-Ville \| Deep Cultu…` | Title VN: Có; Text VN lọt (23 đoạn): `Temple ancestral Bửu Thạnh - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/tu-vien-khanh-an | `200` | `Tu viện Khánh An - Hồ Chí Minh \| Deep Culture` | `Monastère Khánh An - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/viet-nam-quoc-tu | `200` | `Việt Nam Quốc Tự - Hồ Chí Minh \| Deep Culture` | `Việt Nam Quốc Tự - Ho Chi Minh-Ville \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Việt Nam Quốc Tự - Ho Chi Minh-Ville \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hoi-giong-phu-dong-kich-truong-dan-gian-ben-bo-song-duong | `200` | `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống …` | `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống …` | Title VN: Có; Text VN lọt (19 đoạn): `Hội Gióng Phù Đổng - Kịch trường dân gian bên bờ sông Đuống - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hoi-khan-hoa-mau-don-chua-phat-tich-nep-xuan-thanh-nha-vung-kinh-bac | `200` | `Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng …` | `Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng …` | Title VN: Có; Text VN lọt (21 đoạn): `Hội Khán hoa mẫu đơn chùa Phật Tích-nếp xuân thanh nhã vùng Kinh Bắc - Bac Ninh \| Deep Cu…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-mien-kinh-bac | `200` | `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt -…` | `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt -…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội Đền Hai Bà Trưng - Giữ hào khí nữ anh hùng đất Việt - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hoi-lim-am-vang-cau-hat-quan-ho-giua-vung-kinh-bac | `200` | `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bắc N…` | `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bac N…` | Title VN: Có; Text VN lọt (24 đoạn): `Hội Lim - Âm vang câu hát Quan họ giữa vùng Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/bao-tang-co-vat-cung-dinh | `200` | `Bảo tàng Cổ vật Cung đình - Huế \| Deep Culture` | `Musée des Antiquités de la Cour royale - Hué \| Deep Culture` | Title VN: Không; Text VN lọt (22 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-giac-luong | `200` | `Chùa Giác Lương - Huế \| Deep Culture` | `Pagode Giác Lương - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Giác Lương - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-huyen-khong-son-thuong | `200` | `Chùa Huyền Không Sơn Thượng - Huế \| Deep Culture` | `Pagode Huyền Không Sơn Thượng - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Huyền Không Sơn Thượng - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-thien-mu | `200` | `Chùa Thiên Mụ - Huế \| Deep Culture` | `Pagode Thiên Mụ - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Thiên Mụ - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/cung-an-dinh | `200` | `Cung An Định - Huế \| Deep Culture` | `Palais An Định - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Palais An Định - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | `200` | `Đại nội Huế (Ngọ môn, Kỳ đài, Điện Thái Hòa, Đại Cung Môn, C…` | `Cité impériale de Hué (Ngọ môn, Kỳ đài, Điện Thái Hòa, Đại C…` | Title VN: Có; Text VN lọt (24 đoạn): `Cité impériale de Hué (Ngọ môn, Kỳ đài, Điện Thái Hòa, Đại Cung Môn, Cung Diên Thọ, Phủ Nộ…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/dien-hon-chen | `200` | `Điện Hòn Chén - Huế \| Deep Culture` | `Điện Hòn Chén - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Điện Hòn Chén - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/khu-di-tich-lich-su-chin-ham | `200` | `Khu di tích lịch sử Chín Hầm - Huế \| Deep Culture` | `Site historique de Chin Ham - Hué \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-co-phuoc-tich | `200` | `Làng cổ Phước Tích - Huế \| Deep Culture` | `Village ancien de Phước Tích - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Village ancien de Phước Tích - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-dan-lat-bao-la | `200` | `Làng đan lát Bao La - Huế \| Deep Culture` | `Village de vannerie Bao La - Hué \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-duc-duc | `200` | `Lăng Dục Đức - Huế \| Deep Culture` | `Tombeau de Dục Đức - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Tombeau de Dục Đức - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-gia-long | `200` | `Lăng Gia Long - Huế \| Deep Culture` | `Tombeau de Gia Long - Hué \| Deep Culture` | Title VN: Không; Text VN lọt (25 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-hoa-giay-thanh-tien | `200` | `Làng hoa giấy Thanh Tiên - Huế \| Deep Culture` | `Village de fleurs en papier Thanh Tiên - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Village de fleurs en papier Thanh Tiên - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-huong-thuy-xuan | `200` | `Làng hương Thủy Xuân - Huế \| Deep Culture` | `Village d'encens de Thủy Xuân - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Village d'encens de Thủy Xuân - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-khai-dinh | `200` | `Lăng Khải Định - Huế \| Deep Culture` | `Mausolée de Khải Định - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Mausolée de Khải Định - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-minh-mang | `200` | `Lăng Minh Mạng - Huế \| Deep Culture` | `Tombeau de Minh Mạng - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Tombeau de Minh Mạng - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-sinh | `200` | `Làng Sình - Huế \| Deep Culture` | `Làng Sình - Hué \| Deep Culture` | Title VN: Không; Text VN lọt (24 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-tu-duc | `200` | `Lăng Tự Đức - Huế \| Deep Culture` | `Tombeau de Tự Đức - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Tombeau de Tự Đức - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/nha-luu-niem-thoi-nien-thieu-cua-chu-tich-ho-chi-minh-tai-duong-mai-thuc-loan | `200` | `Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đư…` | `Maison commémorative de la jeunesse du Président Hô Chi Minh…` | Title VN: Có; Text VN lọt (22 đoạn): `Maison commémorative de la jeunesse du Président Hô Chi Minh, rue Mai Thúc Loan - Hué \| D…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hue/truong-quoc-hoc-hue | `200` | `Trường Quốc học Huế - Huế \| Deep Culture` | `Lycée Quốc Học Huế - Hué \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Lycée Quốc Học Huế - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-chuong | `200` | `Chùa Chuông - Hưng Yên \| Deep Culture` | `Pagode de la Cloche - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-huong-lang | `200` | `Chùa Hương Lãng - Hưng Yên \| Deep Culture` | `Pagode Hương Lãng - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Pagode Hương Lãng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-keo-thai-binh | `200` | `Chùa Keo (Thái Bình) - Hưng Yên \| Deep Culture` | `Pagode Keo (Thái Bình) - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-nom | `200` | `Chùa Nôm - Hưng Yên \| Deep Culture` | `Pagode Chùa Nôm - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Chùa Nôm - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | `200` | `Chùa Thái Lạc (Chùa Pháp Vân) - Hưng Yên \| Deep Culture` | `Pagode Thái Lạc (Pagode Pháp Vân) - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Thái Lạc (Pagode Pháp Vân) - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-a-sao | `200` | `Đền A Sào - Hưng Yên \| Deep Culture` | `Temple d'A Sào - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-an-xa-den-dau-an | `200` | `Đền An Xá (Đền Đậu An) - Hưng Yên \| Deep Culture` | `Temple d'An Xá (Temple de Đậu An) - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Temple d'An Xá (Temple de Đậu An) - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-da-trach-den-hoa | `200` | `Đền Dạ Trạch (Đền Hóa) - Hưng Yên \| Deep Culture` | `Temple de Dạ Trạch (Temple de Hóa) - Hung Yen \| Deep Cultur…` | Title VN: Có; Text VN lọt (14 đoạn): `Temple de Dạ Trạch (Temple de Hóa) - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-dong-bang | `200` | `Đền Đồng Bằng - Hưng Yên \| Deep Culture` | `Temple de Đồng Bằng - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Temple de Đồng Bằng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-het | `200` | `Đền Hét - Hưng Yên \| Deep Culture` | `Temple de Hét - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-mau | `200` | `Đền Mẫu - Hưng Yên \| Deep Culture` | `Temple de la Mère - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-phu-ung | `200` | `Đền Phù Ủng - Hưng Yên \| Deep Culture` | `Temple de Phù Ủng - Hung Yen \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-thien-hau | `200` | `Đền Thiên Hậu - Hưng Yên \| Deep Culture` | `Temple de Thiên Hậu - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple de Thiên Hậu - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/den-tien-la | `200` | `Đền Tiên La - Hưng Yên \| Deep Culture` | `Temple de Tiên La - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Temple de Tiên La - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/dinh-nom | `200` | `Đình Nôm - Hưng Yên \| Deep Culture` | `Maison communale Nôm - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Maison communale Nôm - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/ho-ban-nguyet | `200` | `Hồ Bán Nguyệt - Hưng Yên \| Deep Culture` | `Lac Bán Nguyệt - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Lac Bán Nguyệt - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/lang-nghe-cham-bac-dong-xam-va-den-dong-xam | `200` | `Làng nghề chạm Bạc Đồng Xâm và Đền Đồng Xâm - Hưng Yên \| De…` | `Village artisanal de gravure sur argent de Đồng Xâm et Templ…` | Title VN: Có; Text VN lọt (15 đoạn): `Village artisanal de gravure sur argent de Đồng Xâm et Temple de Đồng Xâm - Hung Yen \| De…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | `200` | `Nhà tưởng niệm Tổng Bí thư Nguyễn Văn Linh - Hưng Yên \| Dee…` | `Maison commémorative du Secrétaire général Nguyễn Văn Linh -…` | Title VN: Có; Text VN lọt (17 đoạn): `Maison commémorative du Secrétaire général Nguyễn Văn Linh - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/quan-the-dinh-den-chua-binh-cach | `200` | `Quần thể Đình – Đền – Chùa Bình Cách - Hưng Yên \| Deep Cult…` | `Complexe du Đình – Temple – Pagode Bình Cách - Hung Yen \| D…` | Title VN: Có; Text VN lọt (14 đoạn): `Complexe du Đình – Temple – Pagode Bình Cách - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/van-mieu-xich-dang | `200` | `Văn miếu Xích Đằng - Hưng Yên \| Deep Culture` | `Temple de la Littérature Xích Đằng - Hung Yen \| Deep Cultur…` | Title VN: Có; Text VN lọt (17 đoạn): `Temple de la Littérature Xích Đằng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/xa-nghia-tru | `200` | `Xã Nghĩa Trụ - Hưng Yên \| Deep Culture` | `Commune de Nghĩa Trụ - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Commune de Nghĩa Trụ - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-gia-khau-1 | `200` | `Bản Gia Khâu 1 - Lai Châu \| Deep Culture` | `Bản Gia Khâu 1 - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Bản Gia Khâu 1 - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-hon | `200` | `Bản Hon - Lai Châu \| Deep Culture` | `Bản Hon - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Bản Hon - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-lao-chai-1 | `200` | `Bản Lao Chải 1 - Lai Châu \| Deep Culture` | `Bản Lao Chải 1 - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Bản Lao Chải 1 - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-lao-ty-phung | `200` | `Bản Lao Tỷ Phùng - Lai Châu \| Deep Culture` | `Bản Lao Tỷ Phùng - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Bản Lao Tỷ Phùng - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-san-thang | `200` | `Bản San Thàng - Lai Châu \| Deep Culture` | `Village de San Thàng - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (20 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-tham | `200` | `Bản Thẳm - Lai Châu \| Deep Culture` | `Bản Thẳm - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Bản Thẳm - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/ban-then | `200` | `Bản Thèn - Lai Châu \| Deep Culture` | `Bản Thèn - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Bản Thèn - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/bao-tang-tinh-lai-chau | `200` | `Bảo tàng tỉnh Lai Châu - Lai Châu \| Deep Culture` | `Musée de la province de Lai Châu - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Musée de la province de Lai Châu - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/cau-kinh | `200` | `Cầu Kính - Lai Châu \| Deep Culture` | `Pont de Verre - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (22 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/chua-linh-son | `200` | `Chùa Linh Sơn - Lai Châu \| Deep Culture` | `Pagode Linh Sơn - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Linh Sơn - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/chua-linh-ung-lai-chau | `200` | `Chùa Linh Ứng Lai Châu - Lai Châu \| Deep Culture` | `Pagode Linh Ứng Lai Châu - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Linh Ứng Lai Châu - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/den-quan-hoang-bay | `200` | `Đền Quan Hoàng Bảy - Lai Châu \| Deep Culture` | `Temple Quan Hoàng Bảy - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple Quan Hoàng Bảy - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/den-tho-vua-le-loi | `200` | `Đền thờ Vua Lê Lợi - Lai Châu \| Deep Culture` | `Temple du Roi Lê Lợi - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple du Roi Lê Lợi - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/dong-thien-duong | `200` | `Động Thiên Đường - Lai Châu \| Deep Culture` | `Grotte Thiên Đường - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Grotte Thiên Đường - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/dong-thien-mon | `200` | `Động Thiên Môn - Lai Châu \| Deep Culture` | `Grotte Thiên Môn - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Grotte Thiên Môn - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/dong-tien-son | `200` | `Động Tiên Sơn - Lai Châu \| Deep Culture` | `Grotte de Tien Son - Lai Chau \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | `200` | `Người Cống - Những dấu ấn văn hóa nơi biên viễn Tây Bắc - La…` | `Les Cống - Empreintes culturelles aux confins du Nord-Ouest …` | Title VN: Có; Text VN lọt (29 đoạn): `Les Cống - Empreintes culturelles aux confins du Nord-Ouest - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/o-quy-ho-tu | `200` | `Ô Quy Hồ Tự - Lai Châu \| Deep Culture` | `Ô Quy Hồ Tự - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Ô Quy Hồ Tự - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/si-thau-chai | `200` | `Sì Thâu Chải - Lai Châu \| Deep Culture` | `Sì Thâu Chải - Lai Chau \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Sì Thâu Chải - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/suoi-vang-thac-tinh-yeu | `200` | `Suối Vàng - Thác Tình Yêu - Lai Châu \| Deep Culture` | `Ruisseau Vàng - Cascade de Tình Yêu - Lai Chau \| Deep Cultu…` | Title VN: Có; Text VN lọt (22 đoạn): `Ruisseau Vàng - Cascade de Tình Yêu - Lai Chau \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/tuong-dai-bac-ho-voi-cac-dan-toc-tinh-lai-chau | `200` | `Tượng đài Bác Hồ với các dân tộc tỉnh Lai Châu - Lai Châu \|…` | `Monument de l'Oncle Hô avec les ethnies de la province de La…` | Title VN: Có; Text VN lọt (20 đoạn): `Monument de l'Oncle Hô avec les ethnies de la province de Lai Châu - Lai Chau \| Deep Cult…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/bao-tang-lam-dong | `200` | `Bảo tàng Lâm Đồng - Lâm Đồng \| Deep Culture` | `Musée de Lâm Đồng - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Musée de Lâm Đồng - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/cho-da-lat | `200` | `Chợ Đà Lạt - Lâm Đồng \| Deep Culture` | `Marché de Đà Lạt - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Marché de Đà Lạt - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chu-ru-sac-mau-van-hoa-o-giua-dai-ngan-tay-nguyen | `200` | `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lâm Đồ…` | `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lam Do…` | Title VN: Có; Text VN lọt (32 đoạn): `Chu Ru - Sắc màu văn hóa ở giữa đại ngàn Tây Nguyên - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-linh-phuoc | `200` | `Chùa Linh Phước - Lâm Đồng \| Deep Culture` | `Pagode Linh Phước - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Linh Phước - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-linh-son | `200` | `Chùa Linh Sơn - Lâm Đồng \| Deep Culture` | `Pagode Linh Sơn - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Linh Sơn - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/chua-tu-quang | `200` | `Chùa Từ Quang - Lâm Đồng \| Deep Culture` | `Pagode Từ Quang - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Từ Quang - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/co-ho-sac-mau-van-hoa-ban-dia-giua-dai-ngan-tay-nguyen | `200` | `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - L…` | `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - L…` | Title VN: Có; Text VN lọt (58 đoạn): `Cơ Ho - Sắc màu văn hóa bản địa giữa đại ngàn Tây Nguyên - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/cung-nam-phuong-hoang-hau | `200` | `Cung Nam Phương Hoàng Hậu - Lâm Đồng \| Deep Culture` | `Palais de l'Impératrice Nam Phương - Lam Dong \| Deep Cultur…` | Title VN: Có; Text VN lọt (17 đoạn): `Palais de l'Impératrice Nam Phương - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/diem-tham-quan-hong-treo-gio-gia-thinh-farm | `200` | `Điểm tham quan Hồng treo gió Gia Thịnh Farm - Lâm Đồng \| De…` | `Site touristique Ferme Gia Thịnh - Kaki séché à l'air - Lam …` | Title VN: Có; Text VN lọt (18 đoạn): `Site touristique Ferme Gia Thịnh - Kaki séché à l'air - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/dinh-i-bao-dai | `200` | `Dinh I Bảo Đại - Lâm Đồng \| Deep Culture` | `Palais I Bảo Đại - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Palais I Bảo Đại - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/dinh-iii-bao-dai | `200` | `Dinh III Bảo Đại - Lâm Đồng \| Deep Culture` | `Palais III de Bảo Đại - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Palais III de Bảo Đại - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/ga-da-lat | `200` | `Ga Đà Lạt - Lâm Đồng \| Deep Culture` | `Gare de Đà Lạt - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Gare de Đà Lạt - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/ho-xuan-huong | `200` | `Hồ Xuân Hương - Lâm Đồng \| Deep Culture` | `Hồ Xuân Hương - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Hồ Xuân Hương - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/lang-hoa-van-thanh | `200` | `Làng hoa Vạn Thành - Lâm Đồng \| Deep Culture` | `Village floral de Vạn Thành - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Village floral de Vạn Thành - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-chanh-toa-giao-phan-da-lat | `200` | `Nhà Thờ Chánh Tòa Giáo Phận Đà Lạt - Lâm Đồng \| Deep Cultur…` | `Cathédrale du Diocèse de Đà Lạt - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Cathédrale du Diocèse de Đà Lạt - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | `200` | `Nhà thờ Giáo xứ Đa Lộc - Lâm Đồng \| Deep Culture` | `Église de la Paroisse de Đa Lộc - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Église de la Paroisse de Đa Lộc - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | `200` | `Nhà thờ Giáo xứ Thánh Mẫu Đà Lạt - Lâm Đồng \| Deep Culture` | `Église de la Paroisse Sainte Mère de Đà Lạt - Lam Dong \| De…` | Title VN: Có; Text VN lọt (18 đoạn): `Église de la Paroisse Sainte Mère de Đà Lạt - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-thien-lam | `200` | `Nhà Thờ Giáo Xứ Thiện Lâm - Lâm Đồng \| Deep Culture` | `Église de la Paroisse de Thiện Lâm - Lam Dong \| Deep Cultur…` | Title VN: Có; Text VN lọt (18 đoạn): `Église de la Paroisse de Thiện Lâm - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-mai-anh | `200` | `Nhà thờ Mai Anh - Lâm Đồng \| Deep Culture` | `Église Mai Anh - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/thanh-that-da-phuoc | `200` | `Thánh thất Đa Phước - Lâm Đồng \| Deep Culture` | `Saint-Siège de Đa Phước - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Saint-Siège de Đa Phước - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/thung-lung-tinh-yeu | `200` | `Thung Lũng Tình Yêu - Lâm Đồng \| Deep Culture` | `Vallée d'Amour - Lam Dong \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/trung-tam-luu-tru-quoc-gia-iv | `200` | `Trung tâm Lưu trữ Quốc gia IV - Lâm Đồng \| Deep Culture` | `Centre des Archives nationales n° IV - Lam Dong \| Deep Cult…` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/truong-cao-dang-da-lat | `200` | `Trường Cao đẳng Đà Lạt - Lâm Đồng \| Deep Culture` | `Collège de Đà Lạt - Lam Dong \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Collège de Đà Lạt - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/vien-nghien-cuu-khoa-hoc-tay-nguyen | `200` | `Viện Nghiên cứu Khoa học Tây Nguyên - Lâm Đồng \| Deep Cultu…` | `Institut de recherche scientifique du Tây Nguyên - Lam Dong …` | Title VN: Có; Text VN lọt (17 đoạn): `Institut de recherche scientifique du Tây Nguyên - Lam Dong \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lang-lua-van-phuc-net-dep-nghe-det-truyen-thong-giua-long-ha-noi | `200` | `Làng lụa Vạn Phúc - nét đẹp nghề dệt truyền thống giữa lòng …` | `Làng lụa Vạn Phúc - nét đẹp nghề dệt truyền thống giữa lòng …` | Title VN: Có; Text VN lọt (20 đoạn): `Làng lụa Vạn Phúc - nét đẹp nghề dệt truyền thống giữa lòng Hà Nội - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lang-nghe-bat-trang | `200` | `Nghề gốm Bát Tràng - Hà Nội \| Deep Culture` | `Nghề gốm Bát Tràng - Hanoï \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Nghề gốm Bát Tràng - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lang-nghe-cham-khac-bac-dong-xam | `200` | `Nghề chạm khắc bạc Đồng Xâm - Hưng Yên \| Deep Culture` | `Nghề chạm khắc bạc Đồng Xâm - Hung Yen \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Nghề chạm khắc bạc Đồng Xâm - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | `200` | `Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh - Thanh…` | `Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh - Thanh…` | Title VN: Có; Text VN lọt (22 đoạn): `Nghề dệt chiếu cói Nga Sơn: nét son văn hóa xứ Thanh - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lang-son/ssac-cham-noi-bien-vien-nguoc-dong-kham-pha-dan-toc-nung | `HTTP 308` | `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc …` | `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc …` | Title VN: Có; Text VN lọt (1 đoạn): `Sắc chàm nơi biên viễn - Ngược dòng khám phá vẻ đẹp dân tộc Nùng - Lang Son \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/ban-cat-cat | `200` | `Bản Cát Cát - Lào Cai \| Deep Culture` | `Bản Cát Cát - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Bản Cát Cát - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/bao-an-thien-tu | `200` | `Bảo An Thiền Tự - Lào Cai \| Deep Culture` | `Temple zen de Bảo An - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple zen de Bảo An - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/bao-tang-tinh-lao-cai | `200` | `Bảo tàng tỉnh Lào Cai - Lào Cai \| Deep Culture` | `Musée de la province de Lào Cai - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/bao-tang-yen-bai | `200` | `Bảo tàng Yên Bái - Lào Cai \| Deep Culture` | `Musée de Yên Bái - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Musée de Yên Bái - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/chua-cam-lo-den-doi-co | `200` | `Chùa Cam Lộ & Đền Đôi Cô - Lào Cai \| Deep Culture` | `Pagode Cam Lộ et Temple Đôi Cô - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Cam Lộ et Temple Đôi Cô - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/chua-tan-bao | `200` | `Chùa Tân Bảo - Lào Cai \| Deep Culture` | `Pagode Tân Bảo - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Tân Bảo - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/chua-tung-lam | `200` | `Chùa Tùng Lâm - Lào Cai \| Deep Culture` | `Pagode Tùng Lâm - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Pagode Tùng Lâm - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-bao-ha | `200` | `Đền Bảo Hà - Lào Cai \| Deep Culture` | `Temple de Bảo Hà - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple de Bảo Hà - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-cam | `200` | `Đền Cấm - Lào Cai \| Deep Culture` | `Temple Cấm - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple Cấm - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-co-tan-an | `200` | `Đền Cô Tân An - Lào Cai \| Deep Culture` | `Temple de Cô Tân An - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple de Cô Tân An - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-co-tan-an-co | `200` | `Đền Cô Tân An Cổ - Lào Cai \| Deep Culture` | `Temple Cô Tân An Cổ - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple Cô Tân An Cổ - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-hang-pho | `200` | `Đền Hàng Phố - Lào Cai \| Deep Culture` | `Temple Hàng Phố - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple Hàng Phố - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau | `200` | `Đền Mẫu - Lào Cai \| Deep Culture` | `Temple de la Mère - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau-son | `200` | `Đền Mẫu Sơn - Lào Cai \| Deep Culture` | `Temple Mẫu Sơn - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple Mẫu Sơn - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau-thuong | `200` | `Đền Mẫu Thượng - Lào Cai \| Deep Culture` | `Temple Mẫu Thượng - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple Mẫu Thượng - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-phuc-khanh | `200` | `Đền Phúc Khánh - Lào Cai \| Deep Culture` | `Temple de Phúc Khánh - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-quan | `200` | `Đền Quan - Lào Cai \| Deep Culture` | `Temple Quan - Lao Cai \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-thuong | `200` | `Đền Thượng - Lào Cai \| Deep Culture` | `Temple Thượng - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple Thượng - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-van-hoa | `200` | `Đền Vạn Hòa - Lào Cai \| Deep Culture` | `Temple Vạn Hòa - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple Vạn Hòa - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/truc-lam-dai-giac | `200` | `Trúc Lâm Đại Giác - Lào Cai \| Deep Culture` | `Trúc Lâm Đại Giác - Lao Cai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Trúc Lâm Đại Giác - Lao Cai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-don-tieng-sam-dau-nam-cua-dan-toc-o-du-tap-quan-dac-trung-noi-thuong-nguon-xu-nghe | `200` | `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trư…` | `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trư…` | Title VN: Có; Text VN lọt (21 đoạn): `Lễ đón tiếng sấm đầu năm của dân tộc Ơ Đu - Tập quán đặc trưng nơi thượng nguồn xứ nghệ - …` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-choi-trau-do-son-bieu-tuong-tinh-than-thuong-vo-cua-nguoi-dan-hai-phong | `200` | `Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của…` | `Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội chọi trâu Đồ Sơn - biểu tượng tinh thần thượng võ của người dân Hải Phòng - Hai Pho…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-chu-dong-tu-tien-dung-dau-an-van-hoa-doi-bo-song-hong | `200` | `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông H…` | `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông H…` | Title VN: Có; Text VN lọt (23 đoạn): `Lễ hội Chử Đồng Tử - Tiên Dung: Dấu ấn văn hóa đôi bờ sông Hồng - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-chua-keo-net-van-hoa-nghin-nam-tren-dat-vu-tien | `200` | `Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên - Hưn…` | `Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên - Hun…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội Chùa Keo-nét văn hóa nghìn năm trên đất Vũ Tiên - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-co-loa-dau-an-lich-su-va-tin-nguong-tren-dat-kinh-do-au-lac | `200` | `Lễ hội Cổ Loa-dấu ấn lịch sử và tín ngưỡng trên đất Kinh đô …` | `Lễ hội Cổ Loa-dấu ấn lịch sử và tín ngưỡng trên đất Kinh đô …` | Title VN: Có; Text VN lọt (22 đoạn): `Lễ hội Cổ Loa-dấu ấn lịch sử và tín ngưỡng trên đất Kinh đô Âu Lạc - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-da-cau-cuop-phet-ban-gian-net-dep-thuong-vo-xu-doai | `200` | `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoà…` | `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoà…` | Title VN: Có; Text VN lọt (18 đoạn): `Lễ hội Đả cầu, cướp phết Bàn Giản - Nét đẹp thượng võ xứ Đoài - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-suoi-mo-khuc-tri-an-vi-thanh-mau-mo-mach-nguon-song | `200` | `Lễ hội đền Suối Mỡ-khúc tri ân vị thánh mẫu mở mạch nguồn số…` | `Lễ hội đền Suối Mỡ-khúc tri ân vị thánh mẫu mở mạch nguồn số…` | Title VN: Có; Text VN lọt (22 đoạn): `Lễ hội đền Suối Mỡ-khúc tri ân vị thánh mẫu mở mạch nguồn sống - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-tho-le-hoan-dau-an-tien-le-tren-dat-xuan-lap | `200` | `Lễ hội đền thờ Lê Hoàn - dấu ấn tiền lê trên đất Xuân Lập - …` | `Lễ hội đền thờ Lê Hoàn - dấu ấn tiền lê trên đất Xuân Lập - …` | Title VN: Có; Text VN lọt (21 đoạn): `Lễ hội đền thờ Lê Hoàn - dấu ấn tiền lê trên đất Xuân Lập - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-den-tien-la-hon-thieng-nu-tuong-vung-dong-bac-bo | `200` | `Lễ hội đền Tiên La-hồn thiêng nữ tướng vùng Đông Bắc Bộ - Hư…` | `Lễ hội đền Tiên La-hồn thiêng nữ tướng vùng Đông Bắc Bộ - Hu…` | Title VN: Có; Text VN lọt (22 đoạn): `Lễ hội đền Tiên La-hồn thiêng nữ tướng vùng Đông Bắc Bộ - Hung Yen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-hoa-ban-dien-bien-sac-trang-nui-rung-va-ban-sac-van-hoa-tay-bac | `200` | `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn…` | `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn…` | Title VN: Có; Text VN lọt (17 đoạn): `Lễ hội Hoa Ban Điện Biên - Sắc trắng núi rừng và bản sắc văn hóa Tây Bắc - Dien Bien \| De…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-ok-om-bok-va-duong-dua-ghe-ngo-cua-nguoi-khmer-nam-bo-khi-ca-dong-song-ho-reo | `200` | `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ…` | `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ…` | Title VN: Có; Text VN lọt (20 đoạn): `Lễ hội Ok Om Bok và đường đua ghe Ngo của người Khmer Nam Bộ - Khi cả dòng sông hò reo - T…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-ruong-bac-thang-mien-doi-ban-sac-van-hoa-muong-trong-ngay-hoi-com-moi | `200` | `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường tron…` | `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường tron…` | Title VN: Có; Text VN lọt (22 đoạn): `Lễ hội Ruộng bậc thang Miền Đồi - Bản sắc văn hóa Mường trong ngày hội cơm mới - Phu Tho \…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-song-son-ba-doi-dau-an-tin-nguong-va-lich-su-xu-thanh | `200` | `Lễ hội Sòng Sơn - Ba Dội: dấu ấn tín ngường và lịch sử xứ Th…` | `Lễ hội Sòng Sơn - Ba Dội: dấu ấn tín ngường và lịch sử xứ Th…` | Title VN: Có; Text VN lọt (19 đoạn): `Lễ hội Sòng Sơn - Ba Dội: dấu ấn tín ngường và lịch sử xứ Thanh - Thanh Hoa \| Deep Cultur…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/le-hoi-vat-cau-nuoc-lang-van-net-dep-thuong-vo-trong-tin-nguong-cau-mua | `200` | `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín n…` | `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín n…` | Title VN: Có; Text VN lọt (22 đoạn): `Lễ hội vật cầu nước làng Vân - Nét đẹp thượng võ trong tín ngưỡng cầu mùa - Bac Ninh \| De…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lon-cap-nach-lai-chau-huong-vi-am-thuc-vung-cao | `200` | `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Toàn quố…` | `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Tout le …` | Title VN: Có; Text VN lọt (20 đoạn): `Lợn Cắp Nách Lai Châu – Hương Vị Ẩm Thực Vùng Cao - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lua-tan-chau-sac-den-ong-muot-tu-trai-mac-nua | `200` | `Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa - An Giang \…` | `Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa - An Giang \…` | Title VN: Có; Text VN lọt (21 đoạn): `Lụa Tân Châu - sắc đen óng mượt từ trái Mặc Nưa - An Giang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/lung-ta-le-hoi-goi-dau-tien-nam-cu-cua-nguoi-thai-trang-o-quynh-nhai-son-la | `200` | `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở …` | `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở …` | Title VN: Có; Text VN lọt (20 đoạn): `Lúng Ta - Lễ hội gội đầu tiễn năm cũ của người Thái Trắng ở Quỳnh Nhai, Sơn La - Son La \|…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/mam-com-tet-mien-bac-huong-vi-cua-nep-nha-va-ngay-doan-vien | `200` | `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên…` | `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên…` | Title VN: Có; Text VN lọt (36 đoạn): `Mâm Cơm Tết Miền Bắc: Hương Vị Của Nếp Nhà Và Ngày Đoàn Viên - Bac Ninh, Cao Bang +10 \| D…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/may-tre-dan-phu-vinh-tinh-hoa-ban-tay-lua-vung-xu-doai | `200` | `Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài - H…` | `Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài - H…` | Title VN: Có; Text VN lọt (21 đoạn): `Mây tre đan Phú Vinh - tinh hoa bàn tay lụa vùng xứ Đoài - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/mi-quang-hon-dat-xu-quang-tren-soi-mi-gao | `200` | `Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Đà Nẵng \| Dee…` | `Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Da Nang \| Dee…` | Title VN: Có; Text VN lọt (23 đoạn): `Mì Quảng - Hồn đất xứ Quảng trên sợi mì gạo - Da Nang \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/mua-roi-viet-nam-nghe-thuat-ke-chuyen-bang-nhung-con-roi | `200` | `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - …` | `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - …` | Title VN: Có; Text VN lọt (27 đoạn): `Múa rối Việt Nam: Nghệ thuật kể chuyện bằng những con rối - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nem-chua-thanh-hoa-vi-chua-cay-goi-trong-la-xanh | `200` | `Nem chua Thanh Hóa – vị chua cay gói trong lá xanh - Thanh H…` | `Nem chua Thanh Hóa – vị chua cay gói trong lá xanh - Thanh H…` | Title VN: Có; Text VN lọt (22 đoạn): `Nem chua Thanh Hóa – vị chua cay gói trong lá xanh - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/net-dep-van-hoa-dan-toc-la-hu-sac-mau-khan-len-giua-dai-ngan-tay-bac | `200` | `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NG…` | `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NG…` | Title VN: Có; Text VN lọt (48 đoạn): `NÉT ĐẸP VĂN HÓA DÂN TỘC LA HỦ – SẮC MÀU KHĂN LEN GIỮA ĐẠI NGÀN TÂY BẮC - Lai Chau \| Deep …` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ngay-van-hoa-viet-nam-tu-ngay-hoi-den-nep-song-dep | `200` | `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Toàn q…` | `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Tout l…` | Title VN: Có; Text VN lọt (21 đoạn): `Ngày Văn hóa Việt Nam: Từ ngày hội đến nếp sống đẹp - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/bao-tang-nghe-an | `200` | `Bảo tàng Nghệ An - Nghệ An \| Deep Culture` | `Musée de Nghệ An - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Musée de Nghệ An - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-can-linh | `200` | `Chùa Cần Linh - Nghệ An \| Deep Culture` | `Pagode Cần Linh - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Cần Linh - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-dai-tue | `200` | `Chùa Đại Tuệ - Nghệ An \| Deep Culture` | `Pagode Đại Tuệ - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Đại Tuệ - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-diec | `200` | `Chùa Diệc - Nghệ An \| Deep Culture` | `Pagode Diệc - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (31 đoạn): `Pagode Diệc - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-duc-hau | `200` | `Chùa Đức Hậu - Nghệ An \| Deep Culture` | `Pagode Đức Hậu - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (27 đoạn): `Pagode Đức Hậu - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-ha | `200` | `Chùa Hà - Nghệ An \| Deep Culture` | `Pagode Hà - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (32 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-hung-khanh | `200` | `Chùa Hưng Khánh - Nghệ An \| Deep Culture` | `Pagode Hưng Khánh - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (27 đoạn): `Pagode Hưng Khánh - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-lam-son | `200` | `Chùa Lam Sơn - Nghệ An \| Deep Culture` | `Pagode Lam Sơn - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Pagode Lam Sơn - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-linh-son-nghe-an | `200` | `Chùa Linh Sơn Nghệ An - Nghệ An \| Deep Culture` | `Pagode Linh Sơn Nghệ An - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (27 đoạn): `Pagode Linh Sơn Nghệ An - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-lo-son | `200` | `Chùa Lô Sơn - Nghệ An \| Deep Culture` | `Pagode Lô Sơn - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (29 đoạn): `Pagode Lô Sơn - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-long-hai | `200` | `Chùa Long Hải - Nghệ An \| Deep Culture` | `Pagode Long Hải - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Pagode Long Hải - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-trang-an | `200` | `Chùa Tràng An - Nghệ An \| Deep Culture` | `Pagode Tràng An - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (20 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-chung-son | `200` | `Đền Chung Sơn - Nghệ An \| Deep Culture` | `Temple de Chung Sơn - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Temple de Chung Sơn - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-con | `200` | `Đền Cờn - Nghệ An \| Deep Culture` | `Temple de Cờn - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Temple de Cờn - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-cuong | `200` | `Đền Cuông - Nghệ An \| Deep Culture` | `Temple de Cuông - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (30 đoạn): `Temple de Cuông - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-dien-co | `200` | `Đền Diên Cờ - Nghệ An \| Deep Culture` | `Temple de Diên Cờ - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (29 đoạn): `Temple de Diên Cờ - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-hong-son | `200` | `Đền Hồng Sơn - Nghệ An \| Deep Culture` | `Temple de Hồng Sơn - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (29 đoạn): `Temple de Hồng Sơn - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-ong-hoang-muoi | `200` | `Đền Ông Hoàng Mười - Nghệ An \| Deep Culture` | `Temple Ông Hoàng Mười - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (39 đoạn): `Temple Ông Hoàng Mười - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-tho-hong-hung-dat | `200` | `Đền thờ Hồng Hưng Dật - Nghệ An \| Deep Culture` | `Temple de Hồng Hưng Dật - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (30 đoạn): `Temple de Hồng Hưng Dật - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-tho-vua-quang-trung | `200` | `Đền thờ Vua Quang Trung - Nghệ An \| Deep Culture` | `Temple du Roi Quang Trung - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (23 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-yen-due | `200` | `Đền Yên Duệ - Nghệ An \| Deep Culture` | `Temple de Yên Duệ - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Temple de Yên Duệ - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/di-tich-luu-niem-phan-boi-chau | `200` | `Di tích lưu niệm Phan Bội Châu - Nghệ An \| Deep Culture` | `Site commémoratif de Phan Bội Châu - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (28 đoạn): `Site commémoratif de Phan Bội Châu - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/dong-yen-co-tu | `200` | `Đông Yên Cổ Tự - Nghệ An \| Deep Culture` | `Pagode ancienne de Dong Yen - Nghe An \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/lang-sen-que-bac | `200` | `Làng Sen Quê Bác - Nghệ An \| Deep Culture` | `Village de Sen, pays natal de l'Oncle Hô - Nghe An \| Deep C…` | Title VN: Có; Text VN lọt (25 đoạn): `Village de Sen, pays natal de l'Oncle Hô - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/nha-tuong-niem-le-hong-phong | `200` | `Nhà tưởng niệm Lê Hồng Phong - Nghệ An \| Deep Culture` | `Mémorial Lê Hồng Phong - Nghe An \| Deep Culture` | Title VN: Có; Text VN lọt (37 đoạn): `Mémorial Lê Hồng Phong - Nghe An \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-dan-do-thu-sy-net-tinh-xao-tu-nhung-nan-tre-vung-dong-bang | `200` | `Nghề đan đó Thủ Sỹ - Nét tinh xảo từ những nan tre vùng đồng…` | `Nghề đan đó Thủ Sỹ - Nét tinh xảo từ những nan tre vùng đồng…` | Title VN: Có; Text VN lọt (21 đoạn): `Nghề đan đó Thủ Sỹ - Nét tinh xảo từ những nan tre vùng đồng Bằng - Hung Yen \| Deep Cultu…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-thuat-bai-choi-chuyen-ke-tu-nhung-quan-bai-dan-gian | `200` | `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - …` | `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - …` | Title VN: Có; Text VN lọt (16 đoạn): `Nghệ thuật bài chòi: Chuyện kể từ những quân bài dân gian - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | `200` | `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Toàn…` | `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Tout…` | Title VN: Có; Text VN lọt (23 đoạn): `Chèo: Nghệ thuật kể chuyện dân gian của cư dân Bắc Bộ - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nguoc-dong-kham-pha-mau-sac-dan-toc-pu-peo | `200` | `NGƯỢC DÒNG KHÁM PHÁ MÀU SẮC DÂN TỘC PU PÉO - Toàn quốc \| De…` | `NGƯỢC DÒNG KHÁM PHÁ MÀU SẮC DÂN TỘC PU PÉO - Tout le pays \|…` | Title VN: Không; Text VN lọt (1 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/nha-nhac-cung-dinh-hue-am-nhac-trong-nghi-le-trieu-nguyen | `200` | `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn -…` | `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn -…` | Title VN: Có; Text VN lọt (20 đoạn): `Nhã nhạc cung đình Huế: Âm nhạc trong nghi lễ triều Nguyễn - Hué \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-ba-danh | `200` | `Chùa Bà Đanh - Ninh Bình \| Deep Culture` | `Pagode Bà Đanh - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Bà Đanh - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bai-dinh | `200` | `Chùa Bái Đính - Ninh Bình \| Deep Culture` | `Pagode Bái Đính - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Bái Đính - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bau | `200` | `Chùa Bầu - Ninh Bình \| Deep Culture` | `Pagode Bầu - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Bầu - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-bich-dong | `200` | `Chùa Bích Động - Ninh Bình \| Deep Culture` | `Pagode Bích Động - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bích Động - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-co-le | `200` | `Chùa Cổ Lễ - Ninh Bình \| Deep Culture` | `Pagode Cổ Lễ - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Cổ Lễ - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-de-tu | `200` | `Chùa Đệ Tứ - Ninh Bình \| Deep Culture` | `Pagode Đệ Tứ - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Đệ Tứ - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-keo-hanh-thien | `200` | `Chùa Keo Hành Thiện - Ninh Bình \| Deep Culture` | `Pagode Keo Hành Thiện - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Keo Hành Thiện - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-long-doi-son | `200` | `Chùa Long Đọi Sơn - Ninh Bình \| Deep Culture` | `Pagode Long Đọi Sơn - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Long Đọi Sơn - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-luong | `200` | `Chùa Lương - Ninh Bình \| Deep Culture` | `Pagode Lương - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Lương - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-non-nuoc | `200` | `Chùa Non Nước - Ninh Bình \| Deep Culture` | `Pagode Non Nước - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Non Nước - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-pho-minh | `200` | `Chùa Phổ Minh - Ninh Bình \| Deep Culture` | `Pagode Phổ Minh - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phổ Minh - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-phuc-chi | `200` | `Chùa Phúc Chỉ - Ninh Bình \| Deep Culture` | `Pagode Phúc Chỉ - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phúc Chỉ - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-tam-chuc | `200` | `Chùa Tam Chúc - Ninh Bình \| Deep Culture` | `Pagode Tam Chúc - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-lanh-giang | `200` | `Đền Lảnh Giang - Ninh Bình \| Deep Culture` | `Temple de Lảnh Giang - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple de Lảnh Giang - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-thai-vi | `200` | `Đền Thái Vi - Ninh Bình \| Deep Culture` | `Temple Thái Vi - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-tho-truong-han-sieu | `200` | `Đền Thờ Trương Hán Siêu - Ninh Bình \| Deep Culture` | `Temple de Trương Hán Siêu - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple de Trương Hán Siêu - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/den-tran-thuong | `200` | `Đền Trần Thương - Ninh Bình \| Deep Culture` | `Temple Trần Thương - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple Trần Thương - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/khu-di-tich-den-tran | `200` | `Khu di tích Đền Trần - Ninh Bình \| Deep Culture` | `Site des Temples Trần - Ninh Binh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Site des Temples Trần - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/khu-di-tich-lich-su-va-kien-truc-nghe-thuat-co-do-hoa-lu | `200` | `Khu di tích lịch sử và kiến trúc nghệ thuật Cố đô Hoa Lư - N…` | `Site historique et architectural artistique de l'ancienne ca…` | Title VN: Có; Text VN lọt (19 đoạn): `Site historique et architectural artistique de l'ancienne capitale Hoa Lư - Ninh Binh \| D…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/lang-lua-nha-xa | `200` | `Làng lụa Nha Xá - Ninh Bình \| Deep Culture` | `Village de soie Nha Xá - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/nha-luu-niem-co-tong-bi-thu-truong-chinh | `200` | `Nhà lưu niệm cố Tổng bí thư Trường Chinh - Ninh Bình \| Deep…` | `Maison commémorative du défunt Secrétaire général Truong Chi…` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/phu-giay | `200` | `Phủ Giầy - Ninh Bình \| Deep Culture` | `Phu Giay - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/quan-the-danh-thang-trang-an | `200` | `Quần thể danh thắng Tràng An - Ninh Bình \| Deep Culture` | `Complexe paysager de Tràng An - Ninh Binh \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/non-la-lang-chuong-net-duyen-tu-nghe-thu-cong-truyen-thong | `200` | `Nón lá làng Chuông - nét duyên từ nghề thủ công truyền thống…` | `Nón lá làng Chuông - nét duyên từ nghề thủ công truyền thống…` | Title VN: Có; Text VN lọt (23 đoạn): `Nón lá làng Chuông - nét duyên từ nghề thủ công truyền thống - Hanoï \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/pa-pinh-top-son-la-dau-an-am-thuc-cua-nguoi-thai-vung-tay-bac | `200` | `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây …` | `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây …` | Title VN: Có; Text VN lọt (28 đoạn): `Pa pỉnh tộp Sơn La – Dấu ấn ẩm thực của người Thái vùng Tây Bắc - Tout le pays \| Deep Cul…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/bao-tang-hung-vuong | `200` | `Bảo tàng Hùng Vương - Phú Thọ \| Deep Culture` | `Musée Hùng Vương - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Musée Hùng Vương - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-ha-tien | `200` | `Chùa Hà Tiên - Phú Thọ \| Deep Culture` | `Pagode Hà Tiên - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Hà Tiên - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-khanh | `200` | `Chùa Khánh - Phú Thọ \| Deep Culture` | `Pagode Khanh - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-tich-son | `200` | `Chùa Tích Sơn - Phú Thọ \| Deep Culture` | `Pagode Tích Sơn - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Tích Sơn - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/chua-vinh-ninh | `200` | `Chùa Vĩnh Ninh - Phú Thọ \| Deep Culture` | `Pagode Vĩnh Ninh - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Vĩnh Ninh - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-bac-cung | `200` | `Đền Bắc Cung - Phú Thọ \| Deep Culture` | `Temple de Bắc Cung - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple de Bắc Cung - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-di-nau | `200` | `Đền Dị Nậu - Phú Thọ \| Deep Culture` | `Temple de Dị Nậu - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple de Dị Nậu - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-du-yen | `200` | `Đền Du Yến - Phú Thọ \| Deep Culture` | `Temple de Du Yến - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple de Du Yến - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-lang-suong | `200` | `Đền Lăng Sương - Phú Thọ \| Deep Culture` | `Temple de Lăng Sương - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Temple de Lăng Sương - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-ngu-doi | `200` | `Đền Ngự Dội - Phú Thọ \| Deep Culture` | `Temple Ngự Dội - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Temple Ngự Dội - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-tam-giang-bach-hac | `200` | `Đền Tam Giang Bạch Hạc - Phú Thọ \| Deep Culture` | `Temple Tam Giang Bạch Hạc - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Temple Tam Giang Bạch Hạc - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-tho-quoc-to-lac-long-quan | `200` | `Đền thờ Quốc Tổ Lạc Long Quân - Phú Thọ \| Deep Culture` | `Temple du Fondateur de la Nation Lạc Long Quân - Phu Tho \| …` | Title VN: Có; Text VN lọt (18 đoạn): `Temple du Fondateur de la Nation Lạc Long Quân - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-thuong-bong-lai | `200` | `Đền Thượng Bồng Lai - Phú Thọ \| Deep Culture` | `Temple Thượng Bồng Lai - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple Thượng Bồng Lai - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dinh-huong-canh | `200` | `Đình Hương Canh - Phú Thọ \| Deep Culture` | `Maison communale de Hương Canh - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Maison communale de Hương Canh - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dinh-tho-tang | `200` | `Đình Thổ Tang - Phú Thọ \| Deep Culture` | `Maison communale de Thổ Tang - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Maison communale de Thổ Tang - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dong-tien-phi | `200` | `Động Tiên Phi - Phú Thọ \| Deep Culture` | `Grotte de Tiên Phi - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Grotte de Tiên Phi - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/hang-xom-trai | `200` | `Hang Xóm Trại - Phú Thọ \| Deep Culture` | `Hang Xóm Trại - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Hang Xóm Trại - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | `200` | `Khu di tích lịch sử Đền Hùng - Phú Thọ \| Deep Culture` | `Site historique des Temples des Rois Hùng - Phu Tho \| Deep …` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/khu-di-tich-quoc-gia-dac-biet-tay-thien | `200` | `Khu di tích Quốc Gia Đặc Biệt Tây Thiên - Phú Thọ \| Deep Cu…` | `Site relique national spécial de Tây Thiên - Phu Tho \| Deep…` | Title VN: Có; Text VN lọt (18 đoạn): `Site relique national spécial de Tây Thiên - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/lang-co-hung-lo | `200` | `Làng cổ Hùng Lô - Phú Thọ \| Deep Culture` | `Village ancien de Hùng Lô - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Village ancien de Hùng Lô - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/lang-co-son-vi | `200` | `Làng cổ Sơn Vi - Phú Thọ \| Deep Culture` | `Village ancien de Sơn Vi - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Village ancien de Sơn Vi - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/thap-binh-son | `200` | `Tháp Bình Sơn - Phú Thọ \| Deep Culture` | `Tour Binh Son - Phu Tho \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/thien-vien-truc-lam-tay-thien | `200` | `Thiền viện Trúc Lâm Tây Thiên - Phú Thọ \| Deep Culture` | `Thiền viện Trúc Lâm Tây Thiên - Phu Tho \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Thiền viện Trúc Lâm Tây Thiên - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-bao-linh | `200` | `Chùa Bảo Linh - Quảng Ngãi \| Deep Culture` | `Pagode Bảo Linh - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bảo Linh - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-buu-chau | `200` | `Chùa Bửu Châu - Quảng Ngãi \| Deep Culture` | `Pagode Bửu Châu - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bửu Châu - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-buu-hoa | `200` | `Chùa Bửu Hoà - Quảng Ngãi \| Deep Culture` | `Pagode Bửu Hoà - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Bửu Hoà - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-dieu-giac | `200` | `Chùa Diệu Giác - Quảng Ngãi \| Deep Culture` | `Pagode Diệu Giác - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Diệu Giác - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-hai-lam | `200` | `Chùa Hải Lâm - Quảng Ngãi \| Deep Culture` | `Pagode Hải Lâm - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Hải Lâm - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-hoa-nghiem | `200` | `Chùa Hoa Nghiêm - Quảng Ngãi \| Deep Culture` | `Pagode Hoa Nghiêm - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Hoa Nghiêm - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-khanh-van | `200` | `Chùa Khánh Vân - Quảng Ngãi \| Deep Culture` | `Pagode Khanh Van - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-long-an | `200` | `Chùa Long An - Quảng Ngãi \| Deep Culture` | `Pagode Long An - Quang Ngai \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-minh-duc | `200` | `Chùa Minh Đức - Quảng Ngãi \| Deep Culture` | `Pagode Minh Đức - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Minh Đức - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-pho-hai | `200` | `Chùa Phổ Hải - Quảng Ngãi \| Deep Culture` | `Pagode Phổ Hải - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Phổ Hải - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-pho-quang | `200` | `Chùa Phổ Quang - Quảng Ngãi \| Deep Culture` | `Pagode Phổ Quang - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phổ Quang - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-phuoc-loc | `200` | `Chùa Phước Lộc - Quảng Ngãi \| Deep Culture` | `Pagode Phước Lộc - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phước Lộc - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-thien-an | `200` | `Chùa Thiên Ấn - Quảng Ngãi \| Deep Culture` | `Pagode Thiên Ấn - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Thiên Ấn - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-vinh-an | `200` | `Chùa Vĩnh Ân - Quảng Ngãi \| Deep Culture` | `Pagode Vĩnh Ân - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Vĩnh Ân - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/dien-tho-phat-mau-ly-son | `200` | `Điện Thờ Phật Mẫu Lý Sơn - Quảng Ngãi \| Deep Culture` | `Temple de la Sainte Mère de Lý Sơn - Quang Ngai \| Deep Cult…` | Title VN: Có; Text VN lọt (18 đoạn): `Temple de la Sainte Mère de Lý Sơn - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/nha-tho-quang-ngai | `200` | `Nhà thờ Quảng Ngãi - Quảng Ngãi \| Deep Culture` | `Église de Quảng Ngãi - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Église de Quảng Ngãi - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | `200` | `Nhà trưng bày Đội Hoàng Sa Bắc Hải - Quảng Ngãi \| Deep Cult…` | `Maison d'exposition de la Brigade Hoang Sa Bac Hai - Quang N…` | Title VN: Không; Text VN lọt (10 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/sac-mau-van-hoa-brau-tieng-chieng-tha-noi-nga-ba-bien-gioi | `200` | `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới…` | `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới…` | Title VN: Có; Text VN lọt (54 đoạn): `Sắc màu văn hóa Brâu - Tiếng chiêng Tha nơi ngã ba biên giới - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/thanh-co-quang-ngai | `200` | `Thành cổ Quảng Ngãi - Quảng Ngãi \| Deep Culture` | `Citadelle de Quảng Ngãi - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Citadelle de Quảng Ngãi - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/thanh-that-ly-son | `200` | `Thánh thất Lý Sơn - Quảng Ngãi \| Deep Culture` | `Saint-Siège de Lý Sơn - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Saint-Siège de Lý Sơn - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/tinh-xa-ngoc-duc | `200` | `Tịnh Xá Ngọc Đức - Quảng Ngãi \| Deep Culture` | `Monastère bouddhiste Ngọc Đức - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Monastère bouddhiste Ngọc Đức - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/tinh-xa-ngoc-nghia | `200` | `Tịnh xá Ngọc Nghĩa - Quảng Ngãi \| Deep Culture` | `Monastère bouddhiste Ngọc Nghĩa - Quang Ngai \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Monastère bouddhiste Ngọc Nghĩa - Quang Ngai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/bao-tang-quang-ninh | `200` | `Bảo Tàng Quảng Ninh - Quảng Ninh \| Deep Culture` | `Musée de Quảng Ninh - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Musée de Quảng Ninh - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-bac-ma | `200` | `Chùa Bắc Mã - Quảng Ninh \| Deep Culture` | `Pagode Bắc Mã - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Bắc Mã - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-bao-hai-linh-thong | `200` | `Chùa Bảo Hải Linh Thông - Quảng Ninh \| Deep Culture` | `Pagode Bảo Hải Linh Thông - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Bảo Hải Linh Thông - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-cai-bau | `200` | `Chùa Cái Bầu - Quảng Ninh \| Deep Culture` | `Pagode Cái Bầu - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Pagode Cái Bầu - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-chanh | `200` | `Chùa Chanh - Quảng Ninh \| Deep Culture` | `Pagode Chanh - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (14 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-dong-phuc | `200` | `Chùa Đống Phúc - Quảng Ninh \| Deep Culture` | `Pagode Đống Phúc - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Đống Phúc - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-pha-thien | `200` | `Chùa Phả Thiên - Quảng Ninh \| Deep Culture` | `Pagode Phả Thiên - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Phả Thiên - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-quan-ngoc-thanh | `200` | `Chùa - quán Ngọc Thanh - Quảng Ninh \| Deep Culture` | `Pagode - temple Ngoc Thanh - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (9 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-quynh-lam | `200` | `Chùa Quỳnh Lâm - Quảng Ninh \| Deep Culture` | `Pagode Quỳnh Lâm - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Quỳnh Lâm - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-trung-tiet | `200` | `Chùa Trung Tiết - Quảng Ninh \| Deep Culture` | `Pagode Trung Tiết - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Trung Tiết - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-an-bien | `200` | `Đền An Biên - Quảng Ninh \| Deep Culture` | `Temple An Biên - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple An Biên - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-an-sinh | `200` | `Đền An Sinh - Quảng Ninh \| Deep Culture` | `Temple d'An Sinh - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (10 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-cap-tien | `200` | `Đền Cặp Tiên - Quảng Ninh \| Deep Culture` | `Temple Cặp Tiên - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple Cặp Tiên - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-cua-ong | `200` | `Đền Cửa Ông - Quảng Ninh \| Deep Culture` | `Temple de Cua Ong - Quang Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (13 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-duc-ong-tran-quoc-nghien | `200` | `Đền Đức Ông Trần Quốc Nghiễn - Quảng Ninh \| Deep Culture` | `Temple de Đức Ông Trần Quốc Nghiễn - Quang Ninh \| Deep Cult…` | Title VN: Có; Text VN lọt (22 đoạn): `Temple de Đức Ông Trần Quốc Nghiễn - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/dinh-den-cong | `200` | `Đình Đền Công - Quảng Ninh \| Deep Culture` | `Maison communale Đền Công - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Maison communale Đền Công - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/dinh-yen-giang | `200` | `Đình Yên Giang - Quảng Ninh \| Deep Culture` | `Maison communale Yên Giang - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Maison communale Yên Giang - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/mieu-tien-cong | `200` | `Miếu Tiên Công - Quảng Ninh \| Deep Culture` | `Temple Tiên Công - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple Tiên Công - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/nha-tho-giao-xu-hon-gai | `200` | `Nhà thờ Giáo xứ Hòn Gai - Quảng Ninh \| Deep Culture` | `Église de la paroisse de Hòn Gai - Quang Ninh \| Deep Cultur…` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/thai-mieu-nha-tran | `200` | `Thái miếu nhà Trần - Quảng Ninh \| Deep Culture` | `Thái Miếu de la dynastie Trần - Quang Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Thái Miếu de la dynastie Trần - Quang Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ram-banh-muot-ha-tinh-gion-va-mem-trong-mot-mieng-que | `200` | `Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê - Hà…` | `Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê - Ha…` | Title VN: Có; Text VN lọt (22 đoạn): `Ram bánh mướt Hà Tĩnh – giòn và mềm trong một miếng quê - Ha Tinh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/ro-bam-nghe-thuat-kich-mua-co-dien-cua-nguoi-khmer-nam-bo | `200` | `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ -…` | `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ -…` | Title VN: Có; Text VN lọt (23 đoạn): `Rô băm: Nghệ thuật kịch múa cổ điển của người Khmer Nam Bộ - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/sac-cham-la-chi-di-san-van-hoa-giua-nhung-trien-ruong-bac-thang-dong-bac | `200` | `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc …` | `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc …` | Title VN: Có; Text VN lọt (36 đoạn): `Sắc chàm La Chí – Di sản văn hóa giữa những triền ruộng bậc thang Đông Bắc - Tout le pays …` |
| https://v3-deepculture.vercel.app/fr/van-hoa/sac-mau-kho-mu-ban-hoa-ca-noi-bien-cuong-tay-bac | `200` | `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Toàn qu…` | `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Tout le…` | Title VN: Có; Text VN lọt (38 đoạn): `Sắc màu Khơ Mú - Bản hòa ca nơi biên cương Tây Bắc - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/sac-mau-van-hoa-khmer-nhip-trong-chhay-dam-ben-dong-cuu-long | `200` | `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Lo…` | `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Lo…` | Title VN: Có; Text VN lọt (44 đoạn): `Sắc màu văn hóa Khmer – Nhịp trống Chhay-dăm bên dòng Cửu Long - Tout le pays \| Deep Cult…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/ban-hua-tat | `200` | `Bản Hua Tạt - Sơn La \| Deep Culture` | `Bản Hua Tạt - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Bản Hua Tạt - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/ban-vat | `200` | `Bản Vặt - Sơn La \| Deep Culture` | `Bản Vặt - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Bản Vặt - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/bao-tang-son-la | `200` | `Bảo tàng Sơn La - Sơn La \| Deep Culture` | `Musée de Sơn La - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Musée de Sơn La - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/cho-dem-moc-chau | `200` | `Chợ đêm Mộc Châu - Sơn La \| Deep Culture` | `Marché de nuit de Mộc Châu - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Marché de nuit de Mộc Châu - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/chua-phuong-hoang | `200` | `Chùa Phượng Hoàng - Sơn La \| Deep Culture` | `Pagode Phượng Hoàng - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Phượng Hoàng - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-ha | `200` | `Đền Hạ - Sơn La \| Deep Culture` | `Temple Hạ - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple Hạ - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-nang-han | `200` | `Đền Nàng Han - Sơn La \| Deep Culture` | `Temple de Nàng Han - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-tho-vua-le-thai-tong | `200` | `Đền thờ Vua Lê Thái Tông - Sơn La \| Deep Culture` | `Temple du Roi Lê Thái Tông - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Temple du Roi Lê Thái Tông - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/di-tich-tay-tien | `200` | `Di tích Tây Tiến - Sơn La \| Deep Culture` | `Site historique de Tây Tiến - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Site historique de Tây Tiến - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/don-moc-ly | `200` | `Đồn Mộc Lỵ - Sơn La \| Deep Culture` | `Fort de Mộc Lỵ - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Fort de Mộc Lỵ - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/hang-doi | `200` | `Hang Dơi - Sơn La \| Deep Culture` | `Hang Dơi - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Hang Dơi - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/khu-du-lich-doi-thong-ban-ang | `200` | `Khu du lịch Đồi Thông Bản Áng - Sơn La \| Deep Culture` | `Zone touristique de la Colline des Pins de Bản Áng - Son La …` | Title VN: Có; Text VN lọt (21 đoạn): `Zone touristique de la Colline des Pins de Bản Áng - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/linh-son-thuy-tu | `200` | `Linh Sơn Thủy Từ - Sơn La \| Deep Culture` | `Linh Sơn Thủy Từ - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Linh Sơn Thủy Từ - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/nha-tu-son-la | `200` | `Nhà tù Sơn La - Sơn La \| Deep Culture` | `Prison de Sơn La - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Prison de Sơn La - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/quang-truong-tay-bac | `200` | `Quảng trường Tây Bắc - Sơn La \| Deep Culture` | `Place du Nord-Ouest - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/truc-lam-hang-tech | `200` | `Trúc Lâm Hàng Tếch - Sơn La \| Deep Culture` | `Trúc Lâm Hàng Tếch - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Trúc Lâm Hàng Tếch - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/truc-lam-hung-quoc | `200` | `Trúc Lâm Hưng Quốc - Sơn La \| Deep Culture` | `Trúc Lâm Hưng Quốc - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Trúc Lâm Hưng Quốc - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-dai-lao-viet-lao-kho | `200` | `Tượng đài Lào - Việt (Lao Kho) - Sơn La \| Deep Culture` | `Monument Laos - Viêt Nam (Lao Kho) - Son La \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Monument Laos - Viêt Nam (Lao Kho) - Son La \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-dai-thanh-nien-xung-phong | `200` | `Tượng đài Thanh niên xung phong - Sơn La \| Deep Culture` | `Monument de la Jeunesse de Choc - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-quan-am | `200` | `Tượng Quan Âm - Sơn La \| Deep Culture` | `Statue de Quan Âm - Son La \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-bao-phap | `200` | `Chùa Bảo Pháp - Tây Ninh \| Deep Culture` | `Pagode Bảo Pháp - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Bảo Pháp - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-binh-an | `200` | `Chùa Bình An - Tây Ninh \| Deep Culture` | `Pagode Bình An - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (11 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-cam-phong | `200` | `Chùa Cẩm Phong - Tây Ninh \| Deep Culture` | `Pagode Cẩm Phong - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Cẩm Phong - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hang | `200` | `Chùa Hang - Tây Ninh \| Deep Culture` | `Pagode de la Grotte - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hiep-long | `200` | `Chùa Hiệp Long - Tây Ninh \| Deep Culture` | `Pagode Hiệp Long - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Hiệp Long - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hoa-dong | `200` | `Chùa Hòa Đồng - Tây Ninh \| Deep Culture` | `Pagode Hòa Đồng - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Pagode Hòa Đồng - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-long-an | `200` | `Chùa Long An - Tây Ninh \| Deep Culture` | `Pagode Long An - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-phap-bao | `200` | `Chùa Pháp Bảo - Tây Ninh \| Deep Culture` | `Pagode Pháp Bảo - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Pháp Bảo - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-quan-am | `200` | `Chùa Quan Âm - Tây Ninh \| Deep Culture` | `Chùa Quan Âm - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (19 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-chau | `200` | `Chùa Thiên Châu - Tây Ninh \| Deep Culture` | `Pagode Thiên Châu - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Thiên Châu - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-khanh | `200` | `Chùa Thiên Khánh - Tây Ninh \| Deep Culture` | `Pagode Thiên Khánh - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Thiên Khánh - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | `200` | `Chùa Thiền Lâm (Chùa Gò Kén) - Tây Ninh \| Deep Culture` | `Pagode Thiền Lâm (Pagode Gò Kén) - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Thiền Lâm (Pagode Gò Kén) - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/dia-dao-an-thoi | `200` | `Địa đạo An Thới - Tây Ninh \| Deep Culture` | `Tunnels d'An Thới - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Tunnels d'An Thới - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/khu-di-tich-lich-su-can-cu-trung-uong-cuc-mien-nam | `200` | `Khu di tích lịch sử Căn cứ Trung ương Cục miền Nam - Tây Nin…` | `Site historique de la Base du Comité central du Sud - Tay Ni…` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | `200` | `Linh Sơn Phước Trung Tự - Tây Ninh \| Deep Culture` | `Pagode Linh Sơn Phước Trung - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Pagode Linh Sơn Phước Trung - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/linh-son-tien-thach-tu | `200` | `Linh Sơn Tiên Thạch Tự - Tây Ninh \| Deep Culture` | `Pagode Linh Sơn Tiên Thạch Tự - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Pagode Linh Sơn Tiên Thạch Tự - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/long-chau-phuoc-trung-tu | `200` | `Long Châu Phước Trung Tự - Tây Ninh \| Deep Culture` | `Pagode Long Châu Phước Trung - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Long Châu Phước Trung - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/nui-ba-den | `200` | `Núi Bà Đen - Tây Ninh \| Deep Culture` | `Mont Bà Đen - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Mont Bà Đen - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/quan-am-tu | `200` | `Quan Âm Tự - Tây Ninh \| Deep Culture` | `Pagode Quan Âm - Tay Ninh \| Deep Culture` | Title VN: Không; Text VN lọt (18 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/tinh-xa-truc-lam | `200` | `Tịnh xá Trúc Lâm - Tây Ninh \| Deep Culture` | `Monastère bouddhiste Trúc Lâm - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Monastère bouddhiste Trúc Lâm - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/toa-thanh-tay-ninh | `200` | `Tòa Thánh Tây Ninh - Tây Ninh \| Deep Culture` | `Saint-Siège de Tây Ninh - Tay Ninh \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Saint-Siège de Tây Ninh - Tay Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/bao-tang-atk-dinh-hoa | `200` | `Bảo tàng ATK Định Hóa - Thái Nguyên \| Deep Culture` | `Musée de l'ATK Định Hóa - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Musée de l'ATK Định Hóa - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | `200` | `Bảo tàng Văn hóa các Dân tộc Việt Nam - Thái Nguyên \| Deep …` | `Musée de la Culture des Ethnies du Vietnam - Thai Nguyen \| …` | Title VN: Không; Text VN lọt (23 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-hang | `200` | `Chùa Hang - Thái Nguyên \| Deep Culture` | `Pagode de la Grotte - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (26 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-ho-lenh | `200` | `Chùa Hộ Lệnh - Thái Nguyên \| Deep Culture` | `Pagode Hộ Lệnh - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Hộ Lệnh - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-huong-ap-van-xuan-tu | `200` | `Chùa Hương Ấp - Vạn Xuân Tự - Thái Nguyên \| Deep Culture` | `Pagode Hương Ấp - Vạn Xuân Tự - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Hương Ấp - Vạn Xuân Tự - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-onghong-long-tu | `200` | `Chùa Ông(Hồng Long Tự) - Thái Nguyên \| Deep Culture` | `Pagode Ông (Hồng Long Tự) - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Pagode Ông (Hồng Long Tự) - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-duom | `200` | `Đền Đuổm - Thái Nguyên \| Deep Culture` | `Temple de Đuổm - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (27 đoạn): `Temple de Đuổm - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-luu-nhan-chu | `200` | `Đền Lưu Nhân Chú - Thái Nguyên \| Deep Culture` | `Temple de Lưu Nhân Chú - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (23 đoạn): `Temple de Lưu Nhân Chú - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-muc-tho-duc-vua-ly-nam-de | `200` | `Đền Mục thờ Đức Vua Lý Nam Đế - Thái Nguyên \| Deep Culture` | `Temple de Mục dédié au Roi Lý Nam Đế - Thai Nguyen \| Deep C…` | Title VN: Có; Text VN lọt (19 đoạn): `Temple de Mục dédié au Roi Lý Nam Đế - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-doi-na-pau | `200` | `Di tích Đồi Nà Pậu - Thái Nguyên \| Deep Culture` | `Site de la colline de Nà Pậu - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (24 đoạn): `Site de la colline de Nà Pậu - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-lich-su-dinh-lang-quang | `200` | `Di tích lịch sử Đình làng Quặng - Thái Nguyên \| Deep Cultur…` | `Site historique de la Maison communale du village de Quặng -…` | Title VN: Có; Text VN lọt (28 đoạn): `Site historique de la Maison communale du village de Quặng - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-lich-su-quoc-gia-ban-ca | `200` | `Di tích lịch sử Quốc gia Bản Ca - Thái Nguyên \| Deep Cultur…` | `Site historique national de Bản Ca - Thai Nguyen \| Deep Cul…` | Title VN: Có; Text VN lọt (24 đoạn): `Site historique national de Bản Ca - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | `200` | `Di tích Nhà tù Chợ Chu - Thái Nguyên \| Deep Culture` | `Site de la Prison de Cho Chu - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/dinh-phuong-do | `200` | `Đình Phương Độ - Thái Nguyên \| Deep Culture` | `Maison communale de Phương Độ - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (25 đoạn): `Maison communale de Phương Độ - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/dinh-xuan-la | `200` | `Đình Xuân La - Thái Nguyên \| Deep Culture` | `Maison communale de Xuân La - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (26 đoạn): `Maison communale de Xuân La - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/doi-che-tan-cuong | `200` | `Đồi chè Tân Cương - Thái Nguyên \| Deep Culture` | `Colline de thé de Tân Cương - Thai Nguyen \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Colline de thé de Tân Cương - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/khu-di-tich-27-7 | `200` | `Khu Di tích 27-7 - Thái Nguyên \| Deep Culture` | `Site historique 27-7 - Thai Nguyen \| Deep Culture` | Title VN: Không; Text VN lọt (21 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/khu-di-tich-lich-su-pham-van-dong | `200` | `Khu di tích lịch sử Phạm Văn Đồng - Thái Nguyên \| Deep Cult…` | `Site historique de Phạm Văn Đồng - Thai Nguyen \| Deep Cultu…` | Title VN: Có; Text VN lọt (24 đoạn): `Site historique de Phạm Văn Đồng - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/khu-di-tich-lich-su-quoc-gia-60-liet-si-tnxp-dai-doi-915-doi-91-bac-thai | `200` | `Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Độ…` | `Site du patrimoine historique national des 60 martyrs des Je…` | Title VN: Có; Text VN lọt (24 đoạn): `Site du patrimoine historique national des 60 martyrs des Jeunes volontaires de la Compagn…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/lang-nghe-truyen-thong-banh-chung-bo-dau | `200` | `Làng nghề truyền thống bánh chưng Bờ Đậu - Thái Nguyên \| De…` | `Village artisanal traditionnel du bánh chưng de Bờ Đậu - Tha…` | Title VN: Có; Text VN lọt (24 đoạn): `Village artisanal traditionnel du bánh chưng de Bờ Đậu - Thai Nguyen \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/bao-tang-thanh-hoa | `200` | `Bảo tàng Thanh Hóa - Thanh Hóa \| Deep Culture` | `Musée de Thanh Hóa - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-dai-bi | `200` | `Chùa Đại Bi - Thanh Hóa \| Deep Culture` | `Pagode Đại Bi - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Pagode Đại Bi - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-khai-minh | `200` | `Chùa Khải Minh - Thanh Hóa \| Deep Culture` | `Pagode Khải Minh - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Khải Minh - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-khai-nam | `200` | `Chùa Khải Nam - Thanh Hóa \| Deep Culture` | `Pagode Khải Nam - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Khải Nam - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-lai-thanh | `200` | `Chùa Lại Thành - Thanh Hóa \| Deep Culture` | `Pagode Lại Thành - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Lại Thành - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-sung-nghiem | `200` | `Chùa Sùng Nghiêm - Thanh Hóa \| Deep Culture` | `Pagode Sùng Nghiêm - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (20 đoạn): `Pagode Sùng Nghiêm - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-tang-phuc | `200` | `Chùa Tăng Phúc - Thanh Hóa \| Deep Culture` | `Pagode Tăng Phúc - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Pagode Tăng Phúc - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-thanh-ha | `200` | `Chùa Thanh Hà - Thanh Hóa \| Deep Culture` | `Pagode Thanh Hà - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (15 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-thien-phuc | `200` | `Chùa Thiên Phúc - Thanh Hóa \| Deep Culture` | `Pagode Thiên Phúc - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (15 đoạn): `Pagode Thiên Phúc - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-tranh | `200` | `Chùa Tranh - Thanh Hóa \| Deep Culture` | `Pagode Tranh - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-voi | `200` | `Chùa Voi - Thanh Hóa \| Deep Culture` | `Pagode de l'Éléphant - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-vom | `200` | `Chùa Vồm - Thanh Hóa \| Deep Culture` | `Pagode Vồm - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (16 đoạn): `Pagode Vồm - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | `200` | `Đài tưởng niệm Mẹ Việt Nam - Thanh Hóa \| Deep Culture` | `Monument à la Mère Vietnamienne - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (16 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-ba-trieu | `200` | `Đền Bà Triệu - Thanh Hóa \| Deep Culture` | `Temple de Bà Triệu - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (17 đoạn): `Temple de Bà Triệu - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-co-tien | `200` | `Đền Cô Tiên - Thanh Hóa \| Deep Culture` | `Temple de Cô Tiên - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (14 đoạn): `Temple de Cô Tiên - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-tho-an-duong-vuong | `200` | `Đền thờ An Dương Vương - Thanh Hóa \| Deep Culture` | `Temple d'An Dương Vương - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (21 đoạn): `Temple d'An Dương Vương - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-tho-tong-duy-tan | `200` | `Đền thờ Tống Duy Tân - Thanh Hóa \| Deep Culture` | `Temple de Tống Duy Tân - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (19 đoạn): `Temple de Tống Duy Tân - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/di-tich-lam-kinh | `200` | `Di tích Lam Kinh - Thanh Hóa \| Deep Culture` | `Site de Lam Kinh - Thanh Hoa \| Deep Culture` | Title VN: Không; Text VN lọt (17 đoạn): `Têt Vietnamien 2027` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/dinh-chua-luong-trung | `200` | `Đình Chùa Lương Trung - Thanh Hóa \| Deep Culture` | `Maison communale et Pagode Lương Trung - Thanh Hoa \| Deep C…` | Title VN: Có; Text VN lọt (15 đoạn): `Maison communale et Pagode Lương Trung - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/dong-son-co-tu | `200` | `Đông Sơn Cổ Tự - Thanh Hóa \| Deep Culture` | `Ancienne Pagode de Đông Sơn - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (18 đoạn): `Ancienne Pagode de Đông Sơn - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/thien-vien-truc-lam-ham-rong | `200` | `Thiền viện Trúc Lâm Hàm Rồng - Thanh Hóa \| Deep Culture` | `Thiền viện Trúc Lâm Hàm Rồng - Thanh Hoa \| Deep Culture` | Title VN: Có; Text VN lọt (22 đoạn): `Thiền viện Trúc Lâm Hàm Rồng - Thanh Hoa \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/theo-dau-nghe-ve-tranh-truyen-than-giua-long-ha-noi | `200` | `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Toàn q…` | `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Tout l…` | Title VN: Có; Text VN lọt (24 đoạn): `Theo dấu nghề vẽ tranh truyền thần giữa lòng Hà Nội - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thit-chua-thanh-son-dau-an-am-thuc-cua-nguoi-muong | `200` | `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Toàn …` | `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Tout …` | Title VN: Có; Text VN lọt (24 đoạn): `Thịt Chua Thanh Sơn – Dấu Ấn Ẩm Thực Của Người Mường - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thit-chua-thanh-son-phu-tho-dau-an-am-thuc-cua-nguoi-muong | `200` | `THỊT CHUA THANH SƠN PHÚ THỌ - DẤU ẤN ẨM THỰC CỦA NGƯỜI MƯỜNG…` | `Thịt Chua Thanh Sơn Phú Thọ - Dấu Ấn Ẩm Thực Của Người Mường…` | Title VN: Có; Text VN lọt (31 đoạn): `Thịt Chua Thanh Sơn Phú Thọ - Dấu Ấn Ẩm Thực Của Người Mường - Phu Tho \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tho-cam-hoa-tien-sac-mau-dai-ngan-trong-tung-soi-chi-cua-dong-bao-dan-toc-thai-xu-nghe | `200` | `Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đ…` | `Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đ…` | Title VN: Có; Text VN lọt (21 đoạn): `Thổ cẩm Hoa Tiến - Sắc màu đại ngàn trong từng sợi chỉ của đồng bào dân tộc Thái xứ Nghệ -…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/thom-lung-vit-quay-xu-lang-mon-ngon-gay-thuong-nho | `200` | `Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ - Lạng …` | `Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ - Lang …` | Title VN: Có; Text VN lọt (14 đoạn): `Thơm lừng vịt quay xứ Lạng - món ngon gây thương nhớ - Lang Son \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | `200` | `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc …` | `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc …` | Title VN: Có; Text VN lọt (51 đoạn): `Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc Lô Lô - Tout le pays \| Deep C…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tim-hieu-sac-mau-van-hoa-dan-toc-ba-na-thanh-am-dai-ngan-va-hon-lang-tay-nguyen | `200` | `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn v…` | `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn v…` | Title VN: Có; Text VN lọt (35 đoạn): `Tìm hiểu sắc màu văn hóa dân tộc Ba Na – Thanh âm đại ngàn và hồn làng Tây Nguyên - Tout l…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/trang-an-trong-danh-sach-100-di-san-dia-chat-cua-iugs | `200` | `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh…` | `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh…` | Title VN: Có; Text VN lọt (20 đoạn): `Tràng An trong danh sách 100 di sản địa chất của IUGS - Ninh Binh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tranh-dong-ho-sac-mau-dan-gian-tu-lang-que-kinh-bac | `200` | `Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc - Bắc …` | `Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc - Bac …` | Title VN: Có; Text VN lọt (24 đoạn): `Tranh Đông Hồ - sắc màu dân gian từ làng quê Kinh Bắc - Bac Ninh \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/truyen-thong-va-hien-dai-trong-doi-song-van-hoa-viet-nam | `200` | `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - T…` | `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - T…` | Title VN: Có; Text VN lọt (27 đoạn): `Truyền thống và hiện đại trong đời sống văn hóa Việt Nam - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/tuong-nghe-thuat-san-khau-uoc-le-qua-loi-ca-va-hoa-trang | `200` | `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - …` | `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - …` | Title VN: Có; Text VN lọt (26 đoạn): `Tuồng: Nghệ thuật sân khấu ước lệ qua lời ca và hóa trang - Gia Lai \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/van-hoa-dan-toc-mong-sac-mau-ban-sac-giua-dai-ngan | `200` | `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Toàn q…` | `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Tout l…` | Title VN: Có; Text VN lọt (40 đoạn): `Văn hóa dân tộc Mông: Sắc màu bản sắc giữa đại ngàn - Tout le pays \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/van-hoa-dan-toc-tay-mach-nguon-ben-bi-vung-dong-bac | `200` | `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lạng …` | `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lang …` | Title VN: Có; Text VN lọt (26 đoạn): `VĂN HÓA DÂN TỘC TÀY: MẠCH NGUỒN BỀN BỈ VÙNG ĐÔNG BẮC - Lang Son \| Deep Culture` |
| https://v3-deepculture.vercel.app/fr/van-hoa/viet-nam-dat-muc-tieu-them-it-nhat-5-di-san-the-gioi-truoc-nam-2030 | `200` | `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước …` | `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước …` | Title VN: Có; Text VN lọt (20 đoạn): `Việt Nam đặt mục tiêu thêm ít nhất  5 di sản thế giới trước năm 2030 - Tout le pays \| Dee…` |
| https://v3-deepculture.vercel.app/fr/van-hoa/vu-yen-thang-long-khi-di-san-tro-thanh-trai-nghiem | `200` | `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Toàn q…` | `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Tout l…` | Title VN: Có; Text VN lọt (22 đoạn): `Vũ Yến Thăng Long: Khi di sản trở thành trải nghiệm - Tout le pays \| Deep Culture` |

</details>

