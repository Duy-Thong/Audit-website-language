# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi`

- **Route:** `/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__den-ca-dinh-do-quan-hoang-muoi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟡 MEDIUM | 8 | 0 | 8 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟠 HIGH | 6 | 2 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/den-ca-dinh-do-quan-hoang-muoi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | Đền Cả – Dinh Đô Quan Hoàng Mười hiện thuộc tổ dân phố Hầu Đền, phường Bắc Hồng Lĩnh... | Cả 사당 – Quan Hoàng Mười 저택 hiện thuộc tổ dân phố Hầu Đền, phường Bắc Hồng Lĩnh... | `untranslated_fragment` | Các đoạn blocks[4], [5], [7], [11], [13], [14] chỉ thay mỗi tên đền sang tiếng Hàn rồi giữ nguyên toàn bộ câu tiếng Việt phía sau. | Dịch đầy đủ toàn bộ nội dung thân bài sang tiếng Hàn. |
| `ko` | 🟠 HIGH | `headings[2]` | Đền Cả – Dinh Đô Quan Hoàng Mười bên ngã ba sông linh thiêng | Cả 사당 – Quan Hoàng Mười 저택 bên ngã ba sông linh thiêng | `untranslated_fragment` | Dịch nửa vời, còn sót nguyên cụm tiếng Việt 'bên ngã ba sông linh thiêng' trong tiêu đề tiếng Hàn. | Dịch đầy đủ sang tiếng Hàn: '신성한 세 강 합류 지점의 까 사당 – 꾸안호앙무어이 저택'. |
| `zh` | 🟠 HIGH | `blocks[5]` | ...gắn với tín ngưỡng thờ Quan Hoàng Mười và đời sống tâm linh lâu đời của người dân xứ Nghệ. | ...与十皇爷信仰及乂安地区人民悠久的 spiritual 生活紧密相连。 | `leftover_foreign_word` | Còn sót từ tiếng Anh 'spiritual' xen giữa câu tiếng Trung. | Thay 'spiritual 生活' bằng '精神生活'. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Một trong những hoạt động tạo nên sức sống riêng cho Đền Cả – Dinh Đô Quan Hoàng Mười là lễ hội đua thuyền truyền thống | Cả祠 – Quan Hoàng Mười邸に独自の活気をもたらす活動の一つは、毎年旧正月の3日と4日にミン川で開催される伝統的なボートレースです。早朝から、川の両岸には多くの住民や観光客が集まり、熱気あふれる競争を見守ります。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸に独自の活気をもたらす活動の一つは、毎年旧正月の3日と4日にミン川で開催される伝統的なボートレースです。早朝から、川の両岸には多くの住民や観光客が集まり、熱気あふれる競争を見守ります。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Bên cạnh hội đua thuyền đầu xuân, tháng 10 âm lịch là thời điểm Đền Cả bước vào mùa lễ tiệc Quan Hoàng Mười. Các nghi th | 初春のボートレースに加え、旧暦10月はCả祠がQuan Hoàng Mườiの祭礼の季節に入る時期です。香を捧げる儀式、神輿の行列、チャウヴァンの演芸は、遺跡空間により静かで神聖な趣を添えています。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (初春のボートレースに加え、旧暦10月はCả祠がQuan, Mườiの祭礼の季節に入る時期です。香を捧げる儀式、神輿の行列、チャウヴァンの演芸は、遺跡空間により静かで神聖な趣を添えています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Từ những cuộc đua rộn ràng trên mặt nước đến tiếng chầu văn trong mùa tiệc Hoàng, Đền Cả Hà Tĩnh hiện diện như một điểm | 水面での賑やかなレースからホアン祭りのチャウヴァンの音色まで、Cả祠 Hà Tĩnhは信仰、祭り、水郷文化の特別な出会いの場として存在しています。こうした共同体の営みが、遺跡を単なる古い建造物として保存するだけでなく、今日の人々の生活の中で | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (水面での賑やかなレースからホアン祭りのチャウヴァンの音色まで、Cả祠, Tĩnhは信仰、祭り、水郷文化の特別な出会いの場として存在しています。こうした共同体の営みが、遺跡を単なる古い建造物として保存するだけでなく、今日の人々の生活の中で生き続けさせています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[2]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả祠 - Quan Hoàng Mười邸 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[4]` | Đền Cả – Dinh Đô Quan Hoàng Mười bên ngã ba sông linh thiêng | Cả祠 – Quan Hoàng Mười邸 聖なる三川合流点のほとりにて | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Đền Cả – Dinh Đô Quan Hoàng Mười hiện thuộc tổ dân phố Hầu Đền, phường Bắc Hồng Lĩnh, tỉnh Hà Tĩnh, nằm dưới chân núi Hồ | Cả祠 – Quan Hoàng Mười邸は現在、ハティン省バクホンリン坊ハウデン街区に属し、ホン山の麓、ラム川、ラ川、ミン川の合流地点に位置しています。李朝時代に起源を持ち、800年以上の歴史を持つこの寺は、Mỏ Hạc Linh Từ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸は現在、ハティン省バクホンリン坊ハウデン街区に属し、ホン山の麓、ラム川、ラ川、ミン川の合流地点に位置しています。李朝時代に起源を持ち、800年以上の歴史を持つこの寺は、Mỏ, Hạc, Từとも呼ばれ、Quan, Mười信仰とゲアン地方の人々の長い精神生活に結びついています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[6]` | Mỏ Hạc Linh Từ giữa ngã ba sông | 三川合流点のMỏ Hạc Linh Từ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (三川合流点のMỏ, Hạc, Từ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Điểm đặc biệt đầu tiên của Đền Cả Hà Tĩnh nằm ở thế đất. Đền tọa lạc tại nơi ba dòng sông gặp nhau, tạo nên một không gi | Cả祠 Hà Tĩnhの最初の特徴はその地形にあります。寺は三つの川が合流する場所に位置し、広々としながらも神秘的な色彩豊かな空間を生み出しています。民間の考え方によれば、この土地は鶴が嘴を水面に伸ばす形をしているため、Mỏ Hạc Lin | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Tĩnhの最初の特徴はその地形にあります。寺は三つの川が合流する場所に位置し、広々としながらも神秘的な色彩豊かな空間を生み出しています。民間の考え方によれば、この土地は鶴が嘴を水面に伸ばす形をしているため、Mỏ, Hạc, Từと呼ばれています。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Một trong những hoạt động tạo nên sức sống riêng cho Đền Cả – Dinh Đô Quan Hoàng Mười là lễ hội đua thuyền truyền thống | Một trong những hoạt động tạo nên sức sống riêng cho Cả 사당 – Quan Hoàng Mười 저택 là lễ hội đua thuyền truyền thống trên s | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (trung theo) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Bên cạnh hội đua thuyền đầu xuân, tháng 10 âm lịch là thời điểm Đền Cả bước vào mùa lễ tiệc Quan Hoàng Mười. Các nghi th | Bên cạnh hội đua thuyền đầu xuân, tháng 10 âm lịch là thời điểm Cả 사당 bước vào mùa lễ tiệc Quan Hoàng Mười. Các nghi thứ | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (gian di) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Mỏ Hạc Linh Từ giữa ngã ba sông | Mỏ Hạc Linh Từ giữa ngã ba sông | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Mỏ, Hạc, Từ, giữa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🔵 LOW | `title` | Đền Cả - Dinh Đô Quan Hoàng Mười - Hà Tĩnh \| Deep Culture | Cả 사당 - Quan Hoàng Mười 저택 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
