# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den`

- **Route:** `/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/bun-do-buon-ma-thuot-sac-am-cua-pho-nui-luc-len-den | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[17]` | Bí quyết tạo màu nằm ở những hạt điều màu được đun cùng dầu ăn | 色をつける秘訣は、食用油とともに煮るクチナシの実にある | `cultural_term_error` | Dịch nhầm 'hạt điều màu' thành 'クチナシの実' (hạt dành dành). | 色をつける秘訣は、食用油とともに煮るアナトー（ベニノキ）の実にある |
| `ko` | 🟠 HIGH | `blocks[26]` | mới cảm nhận hết vị ngọt của cua đồng | 논우렁이의 단맛, 메추리알의 고소함 | `mistranslated` | Dịch nhầm 'cua đồng' thành '논우렁이' (ốc bươu/ốc ruộng). | 민물게(논게)의 단맛, 메추리알의 고소함 |
| `ja` | 🟡 MEDIUM | `blocks[28]` | những hàng bún ven đường mới lục tục dọn hàng | 道端のブン屋台がようやくのろのろと店を出し | `mistranslated` | Hiểu nhầm 'lục tục' thành 'のろのろと' (chậm chạp). | 道端のブン屋台が次々と店を出し始め |
| `ja` | 🟡 MEDIUM | `blocks[28]` | Ở Buôn Ma Thuột, muốn ăn bún đỏ, người ta thường phải đợi đến xế chiều. Khi cái nắng cao nguyên dịu dần, những hàng bún | Buôn Ma Thuộtでは、赤いブン（ブン・ドー）を食べたければ、たいてい午後遅くまで待たなければならない。高原の日差しが和らぎ始めるころ、道端のブン屋台がようやくのろのろと店を出し、なかには夜遅くまで売る店もある。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thuộtでは、赤いブン（ブン・ドー）を食べたければ、たいてい午後遅くまで待たなければならない。高原の日差しが和らぎ始めるころ、道端のブン屋台がようやくのろのろと店を出し、なかには夜遅くまで売る店もある。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[31]` | blocks[31] | 故郷を離れた人々の足跡を追うように、ブン・ドーは今や多くの土地で見られるようになった。Hà Nộiでは、太い麺のブンを特注し、Tây Nguyênからアナトー油を取り寄せて色をつける店主もいる。リエウ・トム（エビのすり身団子）もアレンジされ | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nộiでは、太い麺のブンを特注し、Tây) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Nhắc đến những hàng bún đỏ lâu năm ở Buôn Ma Thuột, nhiều người vẫn nhớ góc đường Phan Đình Giót giao với đường Lê Duẩn. | 提到邦美蜀那些经营多年的红米粉摊，许多人仍然记得Phan Đình Giót路与Lê Duẩn路交汇的那个街角。在古树的树荫下，一排排塑料桌椅紧挨着摆放，中间是一锅红艳艳、冒着腾腾热气的汤底。挑担上，一篮篮青菜、豆芽摆在已剥壳的鹌鹑蛋碗旁， | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Duẩn路交汇的那个街角。在古树的树荫下，一排排塑料桌椅紧挨着摆放，中间是一锅红艳艳、冒着腾腾热气的汤底。挑担上，一篮篮青菜、豆芽摆在已剥壳的鹌鹑蛋碗旁，还有一碗猪油渣和一瓶辣椒酱。仅这些配菜就足以成就一碗丰盛的红米粉。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[28]` | Ở Buôn Ma Thuột, muốn ăn bún đỏ, người ta thường phải đợi đến xế chiều. Khi cái nắng cao nguyên dịu dần, những hàng bún | 在Buôn Ma Thuột，想吃红米粉，人们通常得等到傍晚。当高原的暑气渐渐消退，路边的米粉摊才陆续摆开，有些地方一直卖到深夜。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thuột，想吃红米粉，人们通常得等到傍晚。当高原的暑气渐渐消退，路边的米粉摊才陆续摆开，有些地方一直卖到深夜。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[31]` | blocks[31] | 跟着离乡的游子，红米粉如今已出现在许多地方。在Hà Nội，有店主专门定制粗米粉，从Tây Nguyên运来红木油调色。虾酱也被加以变化，捏成一个个大丸子，煮熟后切成适口薄片。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Nội，有店主专门定制粗米粉，从Tây) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
