# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac`

- **Route:** `/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lai-chau__nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 7 | 3 | 3 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 4 | 3 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lai-chau/nguoi-cong-nhung-dau-an-van-hoa-noi-bien-vien-tay-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[20]` | vị chua thanh của cóc rừng... chiếc bánh ngô nếp non trộn mật ong rừng | mit der frischen Säure von Waldkröten... Bánh ngô aus jungem Klebreis mit Waldhonig | `mistranslation` | Dịch sai 'cóc rừng' (quả cóc rừng) thành 'Waldkröten' (con cóc rừng) và dịch sai 'ngô nếp non' (ngô/bắp nếp non) thành 'Klebreis' (gạo nếp). | Säure von wilden Ambarella-Früchten... Maiskuchen aus jungem Klebmais mit Waldhonig |
| `de` | 🟠 HIGH | `blocks[23], blocks[24]` | Nghệ thuật dân gian... nghệ thuật múa dân gian | Volkskunst... Volksmusik | `mistranslation` | Dịch sai 'nghệ thuật múa dân gian' (và 'nghệ thuật dân gian' ở đầu đoạn 24) thành 'Volksmusik' (âm nhạc dân gian) thay vì nghệ thuật múa. | Volkstanzkunst |
| `en` | 🟠 HIGH | `blocks[20]` | món nộm chít non mang chút đắng nhẹ hòa cùng vị chua thanh của cóc rừng | a young chít salad with a slight bitterness blended with the crisp sourness of wild toads | `mistranslation` | Dịch sai nghĩa 'cóc rừng' (quả cóc rừng) thành 'wild toads' (con cóc rừng). | blended with the crisp sourness of wild hog plums (cóc rừng) |
| `en` | 🟠 HIGH | `blocks[4]` | Nếu Tây Bắc là một bức tranh nhiều sắc độ... trong ánh cúc bạc lấp lánh trên ngực áo chàm | Nếu Tây Bắc is a painting of many shades... in the shimmering silver of chrysanthemums on indigo blouses | `mistranslation` | Sót tiếng Việt 'Nếu Tây Bắc' ở đầu câu và dịch sai 'cúc bạc' (khuy/cúc áo bằng bạc) thành 'chrysanthemums' (hoa cúc). | If the Northwest is a painting of many shades... in the shimmering silver buttons on indigo blouses |
| `en` | 🟠 HIGH | `description` | Nếu Tây Bắc là một bức tranh nhiều sắc độ, thì người Cống chính là nét vẽ tinh khôi | Nếu Tây Bắc is a painting of many shades, and the Cống people are the purest stroke | `untranslated_fragment` | Cụm từ tiếng Việt 'Nếu Tây Bắc' bị sót chưa dịch ở đầu câu tiếng Anh, đồng thời dùng 'and' thay vì 'then'. | If the Northwest is a painting of many shades, then the Cống people are the purest stroke |
| `es` | 🟠 HIGH | `blocks[20]` | hòa cùng vị chua thanh của cóc rừng | con el ácido suave del sapo del bosque | `mistranslation` | Dịch sai nghĩa 'cóc rừng' (quả cóc rừng) thành 'sapo del bosque' (con cóc rừng). | con el ácido suave de las ciruelas silvestres (cóc rừng) |
| `fr` | 🟠 HIGH | `blocks[20]` | mêlée à l'acidité fraîche của cóc rừng -> vị chua thanh của cóc rừng | mêlée à l'acidité fraîche du crapaud de forêt | `mistranslation` | Dịch sai nghĩa 'cóc rừng' (quả cóc rừng) thành 'crapaud de forêt' (con cóc rừng). | mêlée à l'acidité fraîche des prunes sauvages (cóc rừng) |
| `ja` | 🟠 HIGH | `blocks[20]` | hòa cùng vị chua thanh của cóc rừng | 森のカエルのさっぱりとした酸味が調和した | `mistranslation` | Dịch sai nghĩa 'cóc rừng' (quả cóc rừng) thành '森のカエル' (ếch rừng). | 森のコックの実（野生のタマゴノキの実）のさっぱりとした酸味が調和した |
| `ja` | 🟠 HIGH | `description, blocks[4]` | Nếu Tây Bắc là một bức tranh nhiều sắc độ... trong ánh cúc bạc lấp lánh trên ngực áo chàm | Nếu Tây Bắcが多様な色合いの絵画であるならば... 藍色の衣の胸にきらめく銀色の菊の光の中に | `mistranslation` | Sót cụm tiếng Việt 'Nếu Tây Bắc' ở đầu câu và dịch sai 'cúc bạc' (cúc áo bạc) thành '銀色の菊' (hoa cúc bạc). | もし西北地方が多様な色合いの絵画であるならば…藍色の衣の胸にきらめく銀のボタンの光の中に |
| `ko` | 🟠 HIGH | `blocks[20]` | hòa cùng vị chua thanh của cóc rừng | 숲속 개구리밥의 상큼한 신맛이 어우러진 | `mistranslation` | Dịch sai nghĩa 'cóc rừng' (quả cóc rừng) thành '개구리밥' (bèo tấm). | 숲속 야생 자두(꼭 능)의 상큼한 신맛이 어우러진 |
| `ko` | 🟠 HIGH | `blocks[7]` | những người già bên dòng Nậm Chà thuộc xã Mường Mô, tỉnh Lai Châu | 라이쩌우성 므엉모 사 낌짜 강가의 노인들은 | `wrong_name` | Chuyển âm sai tên sông 'Nậm Chà' thành '낌짜' (Kim Trà), không nhất quán với '남짜' ở blocks[15]. | 라이쩌우성 므엉모 사 남짜 강가의 노인들은 |
| `ko` | 🟠 HIGH | `description, blocks[4]` | Nếu Tây Bắc là một bức tranh nhiều sắc độ... trong ánh cúc bạc lấp lánh | Nếu Tây Bắc가 여러 색조로 이루어진 한 폭의 그림이라면... 반짝이는 은빛 국화 속에 | `mistranslation` | Sót cụm tiếng Việt 'Nếu Tây Bắc' ở đầu câu và dịch sai 'cúc bạc' (cúc áo bằng bạc) thành '은빛 국화' (hoa cúc bạc). | 만약 서북부가 여러 색조로 이루어진 한 폭의 그림이라면... 반짝이는 은단추 속에 |
| `zh` | 🟠 HIGH | `description, blocks[4]` | Nếu Tây Bắc là một bức tranh nhiều sắc độ... trong ánh cúc bạc lấp lánh trên ngực áo chàm | Nếu Tây Bắc是一幅色彩斑斓的画卷... 保存在靛蓝衣襟上闪烁的银菊纹饰里 | `mistranslation` | Sót cụm tiếng Việt 'Nếu Tây Bắc' ở đầu câu và dịch sai 'cúc bạc' (khuy áo bằng bạc) thành '银菊纹饰' (họa tiết hoa cúc bạc). | 如果说西北是一幅色彩斑斓的画卷……保存在靛蓝衣襟上闪烁的银扣光芒里 |
| `en` | 🟡 MEDIUM | `blocks[15]` | nhà sàn dựng bằng gỗ rừng, tre, nứa, lá cọ... buộc chum rượu cần | stilt houses built of forest wood, bamboo, nứa and palm leaves... a jar of rượu cần is tied | `untranslated_fragment` | Từ tiếng Việt 'nứa' và 'rượu cần' bị sót nguyên dạng giữa câu tiếng Anh không giải thích. | thin bamboo (nứa) ... a jar of stem-wine (rượu cần) |
| `en` | 🟡 MEDIUM | `blocks[22]` | và điệu múa giỏ Pê lêm gian nối dài vòng tay bè bạn. | and the giỏ Pê lêm dance that extends the circle of friendship. | `untranslated_fragment` | Sót từ tiếng Việt 'giỏ' (chiếc giỏ) và làm rơi mất từ 'gian' trong tên điệu múa 'Pê lêm gian'. | and the Pê lêm gian basket dance that extends the circle of friendship. |
| `en` | 🟡 MEDIUM | `headings[11], blocks[31]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu Museum | `untranslated_fragment` | Từ tiếng Việt 'tỉnh' bị sót chưa dịch trong tên bảo tàng. | Lai Chau Provincial Museum |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[31]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物館 | `untranslated_fragment` | Từ tiếng Việt 'tỉnh' bị sót chưa dịch trong tên bảo tàng. | ライチャウ省博物館 |
| `ko` | 🟡 MEDIUM | `headings[11], blocks[31]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu 박물관 | `untranslated_fragment` | Từ tiếng Việt 'tỉnh' bị sót chưa dịch trong tên bảo tàng. | 라이쩌우성 박물관 |
| `zh` | 🟡 MEDIUM | `blocks[18]` | hình người múa cách điệu | stylized 舞蹈人物图案 | `untranslated_fragment` | Sót từ tiếng Anh 'stylized' chưa dịch giữa câu tiếng Trung. | 风格化的舞蹈人物图案 |
| `zh` | 🟡 MEDIUM | `blocks[20]` | bên nồi bánh chưng gói dài nhỏ xinh | 在细长小巧的方形粽旁 | `mistranslation` | Dịch 'gói dài' thành '方形粽' (bánh chưng vuông), mâu thuẫn với '细长' (thon dài). | 在细长小巧的长条粽旁 |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[31]` | Bảo tàng tỉnh Lai Châu | tỉnh Lai Châu博物馆 | `untranslated_fragment` | Từ tiếng Việt 'tỉnh' bị sót chưa dịch trong tên bảo tàng. | 莱州省博物馆 |
| `de` | 🔵 LOW | `blocks[15]` | buộc chum rượu cần | an die ein Krug mit Rượu cần gebunden ist | `untranslated_fragment` | Giữ nguyên từ tiếng Việt 'Rượu cần' giữa câu tiếng Đức mà không giải thích. | an die ein Krug mit Rượu cần (traditionellem Reiswein) gebunden ist |
| `en` | 🔵 LOW | `blocks[27]` | Các nguyên liệu như tre, mây và giang được sử dụng | Materials such as bamboo, rattan, and giang were used | `untranslated_fragment` | Từ tiếng Việt 'giang' (cây giang) bị sót giữa câu tiếng Anh mà không có giải thích. | Materials such as bamboo, rattan, and giang (a type of bamboo) were used |
