# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/chua-hang`

- **Route:** `/van-hoa/thai-nguyen/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/chua-hang | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/chua-hang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[9,18]` | một bài thơ Nôm của Đặng Nghiệm | 쩨(Đặng Nghiệm)의 노미(Nôm) 시 한 수를 | `proper_name_error` | Tên tác giả 'Đặng Nghiệm' bị phiên âm sai hoàn toàn thành '쩨' (ở cả blocks[9] và blocks[18]); 'Nôm' bị viết sai thành '노미'. | 당 응이엠(Đặng Nghiệm)의 놈(Nôm) 시 |
| `zh` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2..18]` | Chùa Hang | hang寺 | `mixed_script_untranslated` | Tên 'Chùa Hang' bị dịch nửa vời thành 'hang寺' (để chữ Latin thường 'hang' ghép với '寺') xuyên suốt cả bài. | 洞寺 |
| `de` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Đức. | Museum für die Kultur der vietnamesischen Ethnien; Pagode Ông (Hồng Long Tự); Nationale Gedenkstätte für 60 gefallene Freiwillige der Kompanie 915, Abt. 91 Bắc Thái |
| `en` | 🟡 MEDIUM | `headings[4,6], blocks[21,23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | Văn hóa các Dân tộc Việt Nam Museum; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Hai địa điểm liên quan bị sót tiếng Việt chưa dịch (một mục dịch nửa vời, một mục để nguyên). | Museum of Cultures of Vietnam's Ethnic Groups; National Historical Relic Site of 60 Fallen Youth Volunteers of Company 915, Unit 91 Bắc Thái |
| `es` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Tây Ban Nha. | Museo de Cultura de las Etnias de Vietnam; Pagoda Ông (Hồng Long Tự); Sitio histórico nacional de los 60 mártires de la Compañía 915, Unidad 91 Bắc Thái |
| `fr` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `untranslated_text` | Ba địa điểm liên quan đầu tiên bị để nguyên tiếng Việt, chưa dịch sang tiếng Pháp. | Musée de la Culture des Ethnies du Vietnam; Pagode Ông (Hồng Long Tự); Site national des 60 martyrs de la Compagnie 915, Détachement 91 Bắc Thái |
| `ja` | 🟡 MEDIUM | `blocks[7]` | một vùng đất đẹp ở Đồng Hỷ | ドンホイの美しい土地 | `proper_name_error` | Địa danh 'Đồng Hỷ' bị phiên âm sai thành 'ドンホイ' (giống Đồng Hới). | ドンヒー（Đồng Hỷ）の美しい土地 |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Văn hóa các Dân tộc Việt Nam博物館; Ông寺; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | Trộn chữ Latin tiếng Việt có dấu với Kanji ở 2 mục đầu và để nguyên tiếng Việt ở mục 3. | ベトナム民族文化博物館; オン寺（紅龍寺）; 国家歴史遺跡バクタイ第91隊第915中隊60烈士記念地区 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Văn hóa các Dân tộc Việt Nam 박물관; Ông 사찰; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | Trộn chữ Latin tiếng Việt có dấu với Hangul ở 2 mục đầu và để nguyên tiếng Việt ở mục 3. | 베트남 민족문화박물관; 옹 사찰; 제915대대 박타이 91부대 청년돌격대 60열사 국가역사유적지 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[21..23]` | Bảo tàng Văn hóa các Dân tộc Việt Nam; Chùa Ông(Hồng Long Tự); Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP... | Văn hóa các Dân tộc Việt Nam博物馆; Ông寺; Khu di tích lịch sử quốc gia 60 liệt sĩ TNXP Đại đội 915, Đội 91 Bắc Thái. | `mixed_script_untranslated` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán ở 2 mục đầu và để nguyên tiếng Việt ở mục 3. | 越南民族文化博物馆; 翁寺; 国家历史遗迹：北太91队915连60名青年突击队烈士纪念地 |
| `ko` | 🔵 LOW | `blocks[7]` | trong đời sống chính trị và văn hóa Đại Việt | 대비에트(Dại Việt)의 정치·문화 생활에서 | `typo` | Lỗi chính tả tên quốc hiệu trong ngoặc đơn: 'Dại Việt' thay vì 'Đại Việt'. | 대비에트(Đại Việt) |
