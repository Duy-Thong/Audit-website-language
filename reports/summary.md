# Tổng hợp Kiểm thử Ngôn ngữ (i18n) — `v3-deepculture.vercel.app`

## 1. Bảng Tổng kết 8 Ngôn ngữ

| Locale | Keys | Critical | Major | Minor | Giống `vi` | Giống `en` | `/van-hoa/*` đã tải | `/van-hoa/*` lẫn tiếng Việt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [vi](./vi.md) | 723 | 0 | 0 | 11 | 0 | 0 | 659 | 0 |
| [en](./en.md) | 723 | 0 | 44 | 11 | 13 | 0 | 659 | 643 |
| [ja](./ja.md) | 723 | 0 | 41 | 18 | 10 | 12 | 659 | 639 |
| [ko](./ko.md) | 723 | 0 | 41 | 19 | 10 | 12 | 659 | 639 |
| [zh](./zh.md) | 723 | 0 | 41 | 17 | 10 | 12 | 659 | 641 |
| [fr](./fr.md) | 723 | 0 | 60 | 33 | 8 | 22 | 659 | 658 |
| [de](./de.md) | 723 | 0 | 40 | 38 | 9 | 26 | 659 | 657 |
| [es](./es.md) | 723 | 0 | 40 | 29 | 9 | 18 | 659 | 657 |

## 2. Chuỗi Tiếng Việt Hardcode trong App JS Chunks

Các chuỗi sau nằm trực tiếp trong JS bundle (không qua `messages` JSON), ảnh hưởng đến tất cả 7 ngôn ngữ ngoài `vi`:

### `_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js` (109 chuỗi)
- `).map(e=>e.trim()).filter(Boolean);for(let e=t.length-1;e>=0;e-=1){let a=t[e],i=a.replace(/^(?:tỉnh|thành\s*phố|tp\.?)\s+/i,`
- `).replace(/Đ/g,`
- `).replace(/đ/g,`
- `. T\xf4i c\xf3 thể gi\xfap bạn t\xecm kiếm, tra cứu nhanh về di t\xedch lịch sử, nguồn gốc lễ hội, tư liệu l\xe0ng nghề, ẩm thực truyền thốn`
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
- `Cao Bằng`
- `Chia sẻ cuộc tr\xf2 chuyện`
- `Chia sẻ li\xean kết`
- `Chưa c\xf3 dữ liệu chi tiết cho địa điểm n\xe0y.`
- `Chọn tỉnh / th\xe0nh phố`
- `Cuộc tr\xf2 chuyện mới`
- `Cần Thơ`
- `Danh s\xe1ch tỉnh th\xe0nh`
- `Danh s\xe1ch địa điểm li\xean quan`
- `Deep Culture AI c\xf3 thể đưa ra c\xe2u trả lời chưa ho\xe0n to\xe0n ch\xednh x\xe1c. H\xe3y x\xe1c thực lại th\xf4ng tin quan trọng.`
- `Di t\xedch lịch sử n\xe0o nổi tiếng ở {province}`
- `Dừng ph\xe1t`
- `Dừng ph\xe1t c\xe2u trả lời`
- `Gợi \xfd c\xe1c địa điểm du lịch nổi bật tại Quảng Ninh`
- `Gợi \xfd c\xe1c địa điểm du lịch nổi bật tại {province}`
- _...và 79 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### `_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js` (3 chuỗi)
- `Ph\xe2n trang khoảnh khắc`
- `Trang trước`
- `Tất cả khoảnh khắc`

### `_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js` (38 chuỗi)
- `54 d\xe2n tộc`
- `C\xe1c khoảnh khắc nổi bật`
- `Chơi ngay`
- `Chơi trực tiếp`
- `Giải tr\xed`
- `H\xf2a m\xecnh v\xe0o kh\xf4ng kh\xed Tết cổ truyền ấm c\xfang b\xean m\xe1i nh\xe0 xưa, c\xf9ng những ch\xfa m\xe8o đ\xe1ng y\xeau chuẩn bị`
- `Học tiếng Việt c\xf9ng Tiếng Việt TV`
- `K\xfd ức Việt`
- `Kh\xe1m ph\xe1 Tết cổ truyền v\xe0 sắc m\xe0u 54 d\xe2n tộc Việt Nam qua c\xe1c tr\xf2 chơi tương t\xe1c, chơi trực tiếp ngay tr\xean Deep C`
- `Kh\xe1m ph\xe1 trang phục & văn h\xf3a 54 d\xe2n tộc Việt Nam`
- `Kh\xe1m ph\xe1 trang phục truyền thống v\xe0 văn h\xf3a đặc sắc của 54 d\xe2n tộc Việt Nam, l\xe0m nhiệm vụ tương t\xe1c v\xe0 sưu tầm ảnh t`
- `N\xean xoay ngang tr\xean điện thoại để c\xf3 trải nghiệm tốt nhất`
- `Sum vầy`
- `Sắc Việt \xb7 H\xe0nh tr\xecnh 54 d\xe2n tộc`
- `T\xecm địa điểm cần check-in`
- `Tr\xf2 chơi văn h\xf3a Việt`
- `Trang phục`
- `Trải nghiệm tương t\xe1c`
- `Trở về m\xe1i nh\xe0 th\xe2n thương của b\xe0 những ng\xe0y gi\xe1p Tết, tận hưởng kh\xf4ng kh\xed sum họp ấm \xe1p b\xean nồi b\xe1nh chưng`
- `Tải lại`
- `Tải ảnh checkin của bạn`
- `Tết Nh\xe0 B\xe0`
- `Tết Nh\xe0 M\xe8o`
- `Tết cổ truyền`
- `X\xf3a địa điểm đ\xe3 chọn`
- `Xếp`
- `hạng`
- `Đ\xf3n xu\xe2n rộn r\xe0ng c\xf9ng gia đ\xecnh m\xe8o Việt`
- `Đ\xf3ng`
- `Đ\xf3ng th\xf4ng b\xe1o`
- _...và 8 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### `_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js` (34 chuỗi)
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
- `Tiếng Ả Rập`
- `gửi b\xe1o c\xe1o`
- `Đ\xe3 ghi nhận g\xf3p \xfd kiểm định của bạn. Cảm ơn bạn!`
- _...và 4 chuỗi khác (xem `data/hardcoded_js_strings.json`)_

### `_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js` (2 chuỗi)
- `B\xe0i viết li\xean quan`
- `C\xe1c b\xe0i viết, video v\xe0 infographic bi\xean tập trong chuy\xean mục Kể chuyện văn h\xf3a hiện được ph\xe1t h\xe0nh bằng tiếng Việt.`

### `_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js` (4 chuỗi)
- `L\xean đầu trang`
- `Mở Trợ l\xfd Deep Culture`
- `Tiếng Việt`
- `Đ\xf3ng th\xf4ng b\xe1o`

### `_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js` (23 chuỗi)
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
- `Tiếng Trung giản thể`
- `Tiếng Việt`
- `Tiếng \xdd`
- `Tiếng Đức`
- `Tiếng Ả Rập`
- `Trạng th\xe1i: Đang ph\xe1t triển`
- `Xem Bản đồ Văn h\xf3a Số`
- `Đường dẫn bạn truy cập kh\xf4ng tồn tại hoặc đ\xe3 được di chuyển trong qu\xe1 tr\xecnh n\xe2ng cấp giao diện Deep Culture V3.`

### `_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js` (25 chuỗi)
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
- `T\xecm kiếm từ kh\xf3a`
- `T\xecm kiếm: Từ kh\xf3a,...`
- `T\xecnh trạng`
- `Th\xf4ng tin cơ bản`
- `Tắt \xe2m thanh`
- `Video d\xf2ng chảy thời gian`
- `loại h\xecnh kh\xe1c:`
- `Điều khiển ph\xf3ng to bản đồ`
- `ĐỊA ĐIỂM ĐƯỢC QUAN T\xc2M NHẤT`
- `đang ph\xe1t triển.')):L(`

### `_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js` (16 chuỗi)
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
- `Tiếng Ả Rập`

