# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac`

- **Route:** `/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__khu-di-tich-chien-thang-ap-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟡 MEDIUM | 5 | 0 | 3 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟠 HIGH | 10 | 1 | 9 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/khu-di-tich-chien-thang-ap-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[8]` | phong trào “Thi đua Ấp Bắc, giết giặc lập công” | “ thi đua Ấp Bắc，杀敌立功”运动 | `untranslated_term` | Để sót cụm tiếng Việt `thi đua Ấp Bắc` giữa câu tiếng Trung kèm khoảng trắng thừa. | Sửa thành `“学习Ấp Bắc，杀敌立功”竞赛运动`. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội Cathedral' \| Chuẩn H1='Immaculate Conception Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='リン・クアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội大聖堂) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội大聖堂' \| Chuẩn H1='無原罪の聖母司教座聖堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang 사찰' \| Chuẩn H1='린광 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội 대성당' \| Chuẩn H1='원죄 없이 잉태되신 성모 마리아 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Khu di tích hiện lưu giữ nhiều công trình và hiện vật gắn với trận Ấp Bắc, nổi bật là tượng đài “Tiểu đội Gang thép” bằn | 遗址区目前保存着许多与Ấp Bắc战斗相关的工程和实物，突出的是青铜“钢铁小队”雕像，重约18吨，由雕塑家阮海设计并制作；旁边是三位钢铁战士的墓室以及M113装甲车、直升机和105毫米火炮等军事实物。一座曾被战士们用作抵御装甲车依托的塔墓仍 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (遗址区目前保存着许多与Ấp, Bắc战斗相关的工程和实物，突出的是青铜“钢铁小队”雕像，重约18吨，由雕塑家阮海设计并制作；旁边是三位钢铁战士的墓室以及M113装甲车、直升机和105毫米火炮等军事实物。一座曾被战士们用作抵御装甲车依托的塔墓仍被保存，作为战斗的直接见证。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='灵光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đức, Mẹ, Nhiễm, Tội大教堂) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội | Đức Mẹ Vô Nhiễm Nguyên Tội大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Đức Mẹ Vô Nhiễm Nguyên Tội' \| Thực tế='Đức Mẹ Vô Nhiễm Nguyên Tội大教堂' \| Chuẩn H1='无原罪圣母主教座堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[2]` | Khu Di tích Chiến thắng Ấp Bắc | Ấp Bắc胜利遗址区 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc胜利遗址区) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | Chiến thắng Ấp Bắc, trận đánh làm phá sản những chiến thuật mới của Mỹ | Ấp Bắc大捷——使美国新战术破产的战斗 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc大捷——使美国新战术破产的战斗) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Di tích Quốc gia đặc biệt Địa điểm Chiến thắng Ấp Bắc nằm tại xã Tân Phú, tỉnh Đồng Tháp, ghi dấu trận đánh ngày 2/1/196 | Ấp Bắc胜利地点国家特别遗迹位于同塔省新富乡，标志着1963年1月2日的战斗，这是抗美时期南方军民的代表性胜利之一。该遗迹于1993年被列为国家级遗迹，并于2022年成为国家特别遗迹。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc胜利地点国家特别遗迹位于同塔省新富乡，标志着1963年1月2日的战斗，这是抗美时期南方军民的代表性胜利之一。该遗迹于1993年被列为国家级遗迹，并于2022年成为国家特别遗迹。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Rạng sáng ngày 2/1/1963, quân đội Việt Nam Cộng hòa với cố vấn Mỹ chỉ huy mở cuộc càn quét lớn vào khu vực Ấp Bắc. Lực l | 1963年1月2日黎明，越南共和国军队在美国顾问指挥下对Ấp Bắc地区发动大规模扫荡。参战力量在兵力和装备上占据压倒性优势，而革命一方仅有约200名枪手，Ấp Bắc的革命力量对抗了2000余名拥有飞机、装甲车和军舰支援的敌军。然而，凭借 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (1963年1月2日黎明，越南共和国军队在美国顾问指挥下对Ấp, Bắc地区发动大规模扫荡。参战力量在兵力和装备上占据压倒性优势，而革命一方仅有约200名枪手，Ấp, Bắc的革命力量对抗了2000余名拥有飞机、装甲车和军舰支援的敌军。然而，凭借工事系统、主动布置阵地以及当地民众的支援，Ấp, Bắc的力量坚守阵地并给敌方造成重大损失，从而击败了美国采用的“直升机运载”和“装甲运载... | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Chiến thắng Ấp Bắc có ý nghĩa vượt ra ngoài phạm vi một trận đánh. Việc chống lại thành công lực lượng được trang bị trự | Ấp Bắc大捷的意义超越了一场战斗的范围。成功对抗配备直升机和M113装甲车的力量表明，解放军有能力应对美国的新作战方式。从此胜利开始，“ thi đua Ấp Bắc，杀敌立功”运动随后在南方广泛传播，使Ấp Bắc之名成为抗“特种战争 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bắc大捷的意义超越了一场战斗的范围。成功对抗配备直升机和M113装甲车的力量表明，解放军有能力应对美国的新作战方式。从此胜利开始，, Bắc，杀敌立功”运动随后在南方广泛传播，使Ấp, Bắc之名成为抗“特种战争”战略初期主动进攻精神的象征。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `headings[3], blocks[6], blocks[7]` | Khoảng 200 tay súng | 約200人の銃士 | `mistranslation` | Dùng từ `銃士` (ngự lâm quân/musketeer) để dịch `tay súng` trong bối cảnh chiến tranh 1963. | Sửa thành `約200人の兵士` hoặc `約200人の戦闘員`. |
| `ja` | 🔵 LOW | `title` | Khu Di tích Chiến thắng Ấp Bắc - Đồng Tháp \| Deep Culture | アップバック勝利遺跡地区 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Khu Di tích Chiến thắng Ấp Bắc - Đồng Tháp \| Deep Culture | 압박 승전 기념 유적지 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
