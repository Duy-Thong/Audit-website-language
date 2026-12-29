# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang`

- **Route:** `/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/banh-da-cua-hai-phong-sac-do-dam-da-cua-dat-cang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[15]` | rủ đi ăn bánh đa cua cùng nem cua bể | 게 국수와 바다게 완자를 함께 먹으러 데려가 | `cultural_term_error` | Dịch nhầm 'nem cua bể' thành '바다게 완자' (thịt viên cua biển). | 게 국수와 바다게 튀김만두(넴 꾸어 베)를 함께 먹으러 |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Thành phần đầu tiên là bánh đa đỏ. Gạo được xay thành bột, tráng thành tấm mỏng rồi cắt sợi, trong đó màu nâu đỏ thường | 첫 번째 구성 요소는 붉은 국수이다. 쌀을 갈아 반죽으로 만들어 얇게 부친 뒤 채로 썰며, 이때 붉은 갈색은 보통 캐러멜 색을 내는 설탕 시럽으로 만든다. 면발은 굵고 탄력 있으면서 부드러워, 뜨거운 국물에 말아도 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lốt, chương)을) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Bánh đa cua Hải Phòng – Sắc đỏ đậm đà của đất Cảng | 하이퐁 게 국수(Bánh đa cua Hải Phòng) – 항구 도시의 깊고 진한 붉은 빛 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (đa, Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Sợi bánh đa nâu đỏ, gạch cua vàng óng, rau muống xanh mướt cùng hành phi thơm lừng làm nên bát bánh đa cua Hải Phòng rực | 붉은 갈색의 국수 면발, 노랗게 빛나는 게알, 싱그러운 초록의 모닝글로리, 향긋한 튀긴 샬롯이 어우러져 형형색색의 하이퐁 게 국수 한 그릇을 완성한다. 즈엉항껜(Dư Hàng Kênh) 지역, 레쩐(Lê Chân) | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (즈엉항껜(Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Làm nên sợi bánh ấy phải kể đến vùng Dư Hàng Kênh, trước thuộc quận Lê Chân, nay thuộc phường Lê Chân, được biết đến là | 그 면발을 만들어 온 곳으로 즈엉항껜(Dư Hàng Kênh) 지역을 꼽을 수 있다. 이곳은 이전에는 레쩐(Lê Chân) 꾸언에 속했고 지금은 레쩐 프엉에 속하며, 하이퐁에서 가장 중요한 붉은 국수 제조지로 알려져 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (즈엉항껜(Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[4]` | Ký ức đô thị, kỷ lục và hành trình giữ nghề | 도시의 기억, 기록, 그리고 직업을 지키는 여정 | `unnatural_phrasing` | Dịch 'nghề' (nghề truyền thống) thành '직업' (việc làm). | 도시의 기억, 기록, 그리고 전통을 지키는 여정 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Thành phần đầu tiên là bánh đa đỏ. Gạo được xay thành bột, tráng thành tấm mỏng rồi cắt sợi, trong đó màu nâu đỏ thường | 第一种原料是红宽粉。大米磨成粉浆，摊成薄片再切成丝，其中棕红色通常由糖色水调成。粉条粗大、柔韧而软糯，浇上热汤后仍能保持口感和筋道，不会软烂。第二种原料是田蟹。蟹洗净后捣碎或绞碎，滤出汁水煮成浮起的肥美蟹肉块，蟹膏则煸香，用以增色提味。第三 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (chương”。除了田蟹，这座海滨城市还有海蟹宽粉、螳螂虾海鲜宽粉，体现了海洋的优势与厨师的创意。一碗上乘的蟹肉宽粉，要求粉条不烂、汤头清甜、田蟹香气浓郁而不腥。天然鲜甜、蟹膏的肥腴与辛辣的和谐交融，成就了圆满的整体风味。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bánh đa cua được ăn quanh năm vào bữa sáng, bữa trưa hay buổi tối. Nhiều thế hệ người Hải Phòng lớn lên cùng tiếng gọi h | 蟹肉宽粉一年四季皆可食用，无论早餐、午餐还是晚餐。许多代海防人在叫卖声和巷陌间飘散的蟹膏煸香中长大。吃法不讲究，价格亲民，使这道美食属于广大民众，甚至被比作家乡的真诚与豪爽。招待远方来客时，本地人常带朋友去吃蟹肉宽粉配海蟹春卷，让客人完整体 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (蟹肉宽粉一年四季皆可食用，无论早餐、午餐还是晚餐。许多代海防人在叫卖声和巷陌间飘散的蟹膏煸香中长大。吃法不讲究，价格亲民，使这道美食属于广大民众，甚至被比作家乡的真诚与豪爽。招待远方来客时，本地人常带朋友去吃蟹肉宽粉配海蟹春卷，让客人完整体会田野与海洋的交融。这条产业链养活了许多摊贩、宽粉师傅、蟹和青菜的收购者，为城市的日夜经济增添了活力。2012年8月1日，海防蟹肉宽粉获亚洲纪... | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Sợi bánh đa nâu đỏ, gạch cua vàng óng, rau muống xanh mướt cùng hành phi thơm lừng làm nên bát bánh đa cua Hải Phòng rực | 棕红色的宽粉、金黄的蟹膏、翠绿的空心菜与香气扑鼻的炸葱，共同成就了一碗色彩绚烂的海防蟹肉宽粉。这道美食与黎真坊的Dư Hàng Kênh地区紧密相连，既是日常的吃食，也是海港人向远近朋友介绍家乡时寄托的一份自豪。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (棕红色的宽粉、金黄的蟹膏、翠绿的空心菜与香气扑鼻的炸葱，共同成就了一碗色彩绚烂的海防蟹肉宽粉。这道美食与黎真坊的Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[9]` | Làm nên sợi bánh ấy phải kể đến vùng Dư Hàng Kênh, trước thuộc quận Lê Chân, nay thuộc phường Lê Chân, được biết đến là | 成就这宽粉的，不能不提Dư Hàng Kênh地区，此地原属黎真郡，今属黎真坊，是海防最重要的红宽粉产地之一。粉坊近在咫尺，食肆就在旁边，制粉的手艺与品尝的乐趣就这样交织在一起，形成了难以混淆的独特风貌。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (成就这宽粉的，不能不提Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
