# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/chua-onghong-long-tu`

- **Route:** `/van-hoa/thai-nguyen/chua-onghong-long-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/chua-onghong-long-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__chua-onghong-long-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/chua-onghong-long-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6]` | do Trịnh Văn Cấn, thường gọi là Đội Cấn, và Lương Ngọc Quyến lãnh đạo. | これはチャン・ヴァン・カン（通称ドイ・カン）とルオン・ゴック・クエンによって指導された | `wrong_person_name` | Dịch sai họ nhân vật lịch sử: 'Trịnh Văn Cấn' bị phiên âm thành 'チャン・ヴァン・カン' (Trần Văn Cấn). | チン・ヴァン・カン（通称ドイ・カン） |
| `ja` | 🟠 HIGH | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam博物館 | `mixed_language` | Trộn tiếng Việt có dấu với chữ Hán/Nhật '博物館' ở mục địa điểm gần đây (lặp lại ở blocks[20]). | ベトナム民族文化博物館 |
| `ko` | 🟠 HIGH | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam 박물관 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Hàn '박물관' ở mục địa điểm gần đây (lặp lại ở blocks[20]). | 베트남 민족문화박물관 |
| `zh` | 🟠 HIGH | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam博物馆 | `mixed_language` | Trộn tiếng Việt có dấu với tiếng Trung '博物馆' ở mục địa điểm gần đây (lặp lại ở blocks[20]). | 越南民族文化博物馆 |
| `de` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Bảo tàng Văn hóa các Dân tộc Việt Nam | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Đức (lặp lại ở blocks[20], và tương tự với headings[5], headings[6]). | Museum für die Kultur der vietnamesischen Ethnien |
| `en` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Văn hóa các Dân tộc Việt Nam Museum | `mixed_language` | Sót cụm tiếng Việt có dấu 'Văn hóa các Dân tộc Việt Nam' ghép với 'Museum' (lặp lại ở blocks[20]). | Museum of Cultures of Vietnam's Ethnic Groups |
| `en` | 🟡 MEDIUM | `headings[5]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Anh (lặp lại ở blocks[21]). | National Historical Relic Site of 60 Fallen Youth Volunteers of Company 915, Team 91 Bắc Thái |
| `es` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Bảo tàng Văn hóa các Dân tộc Việt Nam | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha (lặp lại ở blocks[20], và tương tự với headings[5], headings[6]). | Museo de Cultura de las Etnias de Vietnam |
| `fr` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Bảo tàng Văn hóa các Dân tộc Việt Nam | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Pháp (lặp lại ở blocks[20], và tương tự với headings[5], headings[6]). | Musée de la Culture des Ethnies du Vietnam |
| `ja` | 🟡 MEDIUM | `headings[5]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Nhật (lặp lại ở blocks[21]). | 国家歴史遺跡 青年突撃隊第915中隊・バクタイ第91隊60烈士記念地区 |
| `ko` | 🟡 MEDIUM | `headings[5]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Hàn (lặp lại ở blocks[21]). | 제915중대 박타이 91부대 청년돌격대 60열사 국가역사유적지 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | gồm đồi Bầu, Gò Trại, Bà Cụ, Tăng Xê và Cụ Lân | 包括油丘（đồi Bầu）、寨丘（Gò Trại）、婆姑（Bà Cụ）、增西（Tăng Xê）和姑麟（Cụ Lân） | `mistranslation` | Dịch nhầm 'đồi Bầu' thành '油丘' (nhầm 'Bầu' với 'Dầu'). | 瓢丘（đồi Bầu）或音译为宝丘（đồi Bầu） |
| `zh` | 🟡 MEDIUM | `headings[5]` | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_nearby_place` | Mục địa điểm gần đây chưa được dịch sang tiếng Trung (lặp lại ở blocks[21]). | 国家历史遗迹：北太91队915连60名青年突击队烈士纪念地 |
