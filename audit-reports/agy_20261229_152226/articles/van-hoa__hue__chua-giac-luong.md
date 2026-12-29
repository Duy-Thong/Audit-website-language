# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/chua-giac-luong`

- **Route:** `/van-hoa/hue/chua-giac-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/chua-giac-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__chua-giac-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/chua-giac-luong | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 3 | 0 | 2 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings[9]` | Nhà lưu niệm thời niên thiếu của Chủ tịch Hồ Chí Minh tại đường Mai Thúc Loan | マイルアン・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 | `wrong_proper_noun` | Tên đường 'Mai Thúc Loan' bị phiên âm sai thành 'マイルアン・トゥック・ロアン' (Mairuan Thúc Loan) (lặp lại ở blocks[21]). | マイ・トゥック・ロアン通りにあるホー・チ・ミン主席の少年時代の記念館 |
| `de` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba... Những bức hoành phi, câu đối và đối liễn cổ | Auf den Holzelementen, den liên ba... Horizontaltafeln, Parallelsprüche und alten Stelen | `mistranslation` | Từ 'liên ba' bị bỏ sót nguyên dạng và 'đối liễn cổ' bị dịch sai thành 'alten Stelen' (bia đá cổ). | Dịch 'liên ba' (Holzfriese) và 'đối liễn cổ' (alte Spruchbanner). |
| `en` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba và cửa bảng khoa vẫn còn những mảng chạm khắc với các đề tài bát bửu, tứ linh, tứ thời | On the wooden components, liên ba, and cửa bảng khoa, there remain carved panels with themes of bát bửu, tứ linh, tứ thời | `untranslated_fragment` | Nhiều thuật ngữ kiến trúc và mỹ thuật tiếng Việt ('liên ba', 'cửa bảng khoa', 'bát bửu', 'tứ linh', 'tứ thời') bị bỏ sót nguyên dạng giữa câu tiếng Anh. | Dịch nghĩa tiếng Anh các thuật ngữ: wooden friezes, paneled doors, the Eight Treasures, the Four Sacred Creatures, the Four Seasons. |
| `en` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La Village | `untranslated_fragment` | Cụm từ tiếng Việt 'đan lát' (nghề thủ công) bị bỏ sót nguyên dạng trong tiêu đề tiếng Anh (lặp lại ở blocks[16]). | Bao La Bamboo Weaving Village |
| `es` | 🟡 MEDIUM | `blocks[5]` | cùng các vị Dương Phước Pháp, Dương Phước Dã. | junto con los señores Dương Phước Pháp y Dương Phước Đa. | `wrong_proper_noun` | Sai tên nhân vật lịch sử địa phương: 'Dương Phước Dã' bị đổi thành 'Dương Phước Đa'. | junto con los señores Dương Phước Pháp y Dương Phước Dã. |
| `es` | 🟡 MEDIUM | `blocks[8]` | chạm khắc với các đề tài bát bửu, tứ linh, tứ thời | tallados con temas de bát bửu, tứ linh, tứ thời | `untranslated_fragment` | Các thuật ngữ văn hóa tiếng Việt ('bát bửu', 'tứ linh', 'tứ thời') bị bỏ sót nguyên dạng giữa câu tiếng Tây Ban Nha. | tallados con temas de los Ocho Tesoros, los Cuatro Animales Sagrados, las Cuatro Estaciones |
| `fr` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba và cửa bảng khoa... Những bức hoành phi, câu đối và đối liễn cổ | Sur les éléments en bois, les liên ba... Les tableaux horizontaux, les sentences parallèles et les anciennes stèles | `mistranslation` | Từ 'liên ba' bị bỏ sót nguyên dạng và 'đối liễn cổ' bị dịch sai thành 'anciennes stèles' (bia đá cổ). | Dịch 'liên ba' (frises en bois) và dịch 'đối liễn cổ' thành 'bannières/sentences parallèles anciennes'. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Chùa có nguồn gốc từ thời Lê Trung Hưng. | 寺はレ朝中兴期に起源を持ちます。 | `mixed_script` | Dùng chữ Hán giản thể '兴' (Trung Quốc) thay vì chữ Kanji Nhật '興' trong '中興'. | 寺はレ朝中興期に起源を持ちます。 |
| `ja` | 🟡 MEDIUM | `blocks[8]` | Những bức hoành phi, câu đối và đối liễn cổ | 古い横額、対聯、対聯は | `repetition` | Lặp từ '対聯、対聯' liền nhau. | 古い横額や対聯は |
| `ja` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La村 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trước 'Bao La村' (lặp lại ở blocks[16]). | バオラ竹編み村 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phong Thái, thành phố Huế... hiện thuộc phường Phong Thái | 후에시 퐁타이坊... 현재 퐁타이坊에 속하게 되었습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa văn bản tiếng Hàn. | 후에시 퐁타이동... 현재 퐁타이동에 속하게 되었습니다. |
| `ko` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La 마을 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trong tiêu đề tiếng Hàn (lặp lại ở blocks[16]). | 바오라 대나무 공예 마을 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Sau đó, chùa được chuyển về xóm Phước Tự ở đầu làng | 之后，寺被迁至村头靠近蒲江的福 tự 巷。 | `mixed_script` | Trộn chữ Hán và từ tiếng Việt 'tự' trong '福 tự 巷'. | 之后，寺被迁至村头靠近蒲江的福寺巷。 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Làng đan lát Bao La | đan lát Bao La村 | `untranslated_fragment` | Từ tiếng Việt 'đan lát' bị sót nguyên dạng trước 'Bao La村' (lặp lại ở blocks[16]). | 包罗编织村 |
| `de` | 🔵 LOW | `blocks[7]` | mái lợp ngói liệt. | und ein Dach mit liệt-Ziegeln. | `untranslated_fragment` | Từ tiếng Việt 'liệt' bị để nguyên không giải thích. | ...und ein Dach mit flachen Traditionalschindeln (liệt-Ziegeln). |
| `en` | 🔵 LOW | `blocks[7]` | sử dụng hệ khung gỗ truyền thống và mái lợp ngói liệt. | using a traditional wooden frame system and a roof covered with liệt tiles. | `untranslated_fragment` | Từ tiếng Việt 'liệt' trong 'ngói liệt' bị để nguyên giữa câu tiếng Anh không giải thích. | ...covered with flat traditional clay tiles (ngói liệt). |
| `es` | 🔵 LOW | `blocks[11]` | Trong sân chùa còn có một cây sứ cổ | En el patio de la pagoda también hay un antiguo árbol de sứ | `untranslated_fragment` | Từ tiếng Việt 'sứ' (cây hoa sứ/đại) bị để nguyên giữa câu tiếng Tây Ban Nha. | En el patio de la pagoda también hay un antiguo árbol de frangipani |
