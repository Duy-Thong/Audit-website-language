# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-linh-quang`

- **Route:** `/van-hoa/dong-thap/chua-linh-quang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-linh-quang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-linh-quang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-linh-quang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-linh-quang | 🟠 HIGH | 7 | 1 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-linh-quang | 🟠 HIGH | 8 | 1 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-linh-quang | 🟡 MEDIUM | 9 | 0 | 9 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-linh-quang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-linh-quang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[10]` | những tên gọi như “Chùa Một Cột miền Tây” hay “Tây Thiên Nhất Trụ”. | 「メコンデルタの一柱寺」や「西天一流」などの名前でも言及されています。 | `sai thuật ngữ văn hóa` | 'Tây Thiên Nhất Trụ' (西天一柱 - một cột) bị dịch sai chữ Hán thành '西天一流' (Nhất Lưu). | Sửa '西天一流' thành '西天一柱'. |
| `ko` | 🟠 HIGH | `headings[2]` | Chùa Linh Quang, ngôi chùa Một Cột giữa miền Tây | 린광 사원, 미서부의 일주사 | `sai tên địa danh` | 'miền Tây' (Tây Nam Bộ) bị dịch thành '미서부' (trong tiếng Hàn '미서부' chỉ miền Tây nước Mỹ - 美西部); lặp lại ở blocks[4], blocks[10]. | Sửa '미서부' thành '메콩 삼각주' hoặc '남부 서부'. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân Pagoda' \| Chuẩn H1='Phat An Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[11]` | xây theo kiểu nhà rường 5 gian, 2 chái, có 64 cột | construido al estilo de casa comunal de 5 compartimentos, 2 alas, con 64 columnas | `sai thuật ngữ văn hóa` | 'nhà rường' (kiến trúc nhà gỗ truyền thống) bị dịch nhầm thành 'casa comunal' (đình làng). | Sửa 'casa comunal' thành 'casa tradicional de madera (nhà rường)'. |
| `es` | 🟡 MEDIUM | `blocks[11]` | Kết hợp với Liên Hoa Đài giữa hồ | Combinado con el Loto en el estanque | `thiếu ý` | Dịch thiếu chữ 'Đài' trong 'Liên Hoa Đài', chỉ còn 'el Loto' (hoa sen). | Sửa thành 'la Plataforma del Loto (Liên Hoa Đài)'. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Pháp Bảo Tự - Theravāda | Pháp Bảo Tự - Theravāda | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân寺' \| Chuẩn H1='仏恩寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng寺' \| Chuẩn H1='ヴィンチャン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | xây theo kiểu nhà rường 5 gian, 2 chái, có 64 cột | 5칸 2쪽의 집웅식으로 지어졌고, 64개의 기둥 | `dịch sai nghĩa` | 'nhà rường' bị dịch thành '집웅식', là từ sai chính tả/không có nghĩa trong tiếng Hàn. | Sửa thành '전통 목조 가옥(냐르엉) 양식으로'. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Pháp Bảo Tự - Theravāda | Pháp Bảo Tự - Theravāda | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân 사찰' \| Chuẩn H1='팟안 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng 사찰' \| Chuẩn H1='빈짱 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Pháp Bảo Tự - Theravāda | Pháp Bảo Tự - Theravāda | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bảo, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Phật Ân | Phật Ân寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Ân' \| Thực tế='Phật Ân寺' \| Chuẩn H1='佛恩寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vĩnh) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Chùa Vĩnh Tràng | Vĩnh Tràng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vĩnh Tràng' \| Thực tế='Vĩnh Tràng寺' \| Chuẩn H1='永长寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Khu Di tích Chiến thắng Ấp Bắc | Ấp Bắc胜利遗址区 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Ấp, Bắc胜利遗址区) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa Linh Quang tọa lạc tại xã Bình Trưng, tỉnh Đồng Tháp, nổi bật với công trình mô phỏng Chùa Một Cột Hà Nội giữa vùng | 灵光寺坐落于同塔省平中社，以在南部水乡间仿建河内独柱寺的建筑而闻名。该寺由释广基和尚于1937年创建，曾与革命活动相关联，并遭战争摧毁。数十年后，灵光寺得以重建，并建有独柱寺，成为靠近曾见证Ấp Bắc大捷之地的一处独特景点。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (灵光寺坐落于同塔省平中社，以在南部水乡间仿建河内独柱寺的建筑而闻名。该寺由释广基和尚于1937年创建，曾与革命活动相关联，并遭战争摧毁。数十年后，灵光寺得以重建，并建有独柱寺，成为靠近曾见证Ấp, Bắc大捷之地的一处独特景点。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Tháng Giêng năm 1937, Hòa thượng Thích Quảng Cơ từ chùa Linh Phước đến vùng Điềm Hy lập chùa, lấy hiệu Linh Quang Tự. Kh | 1937年正月，释广基和尚从灵福寺来到Điềm Hy地区建寺，取名灵光寺。当时，这是当地少数供民众礼佛和进行信仰活动的场所之一。1940年南圻起义后，寺庙曾庇护革命干部；在抗美战争时期，这里继续被用于支援地方武装力量活动。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (1937年正月，释广基和尚从灵福寺来到Điềm) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Chiến tranh khiến ngôi chùa chịu nhiều tổn thất. Theo tư liệu lịch sử của chùa, đến năm 1967, công trình cũ bị phá hủy t | 战争使寺庙遭受诸多损失。根据寺庙的历史资料，到1967年，旧建筑在轰炸中被摧毁。这一地区也靠近Ấp Bắc战场，即1963年1月2日著名战斗发生之地。这些历史痕迹使灵光寺的故事不仅与宗教相关，也反映了这片土地在20世纪的部分变迁。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (战争使寺庙遭受诸多损失。根据寺庙的历史资料，到1967年，旧建筑在轰炸中被摧毁。这一地区也靠近Ấp, Bắc战场，即1963年1月2日著名战斗发生之地。这些历史痕迹使灵光寺的故事不仅与宗教相关，也反映了这片土地在20世纪的部分变迁。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Linh Quang - Đồng Tháp \| Deep Culture | リン・クアン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Quang - Đồng Tháp \| Deep Culture | 린광 사원 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
