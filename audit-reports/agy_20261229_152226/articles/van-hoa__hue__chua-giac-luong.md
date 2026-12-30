# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/chua-giac-luong`

- **Route:** `/van-hoa/hue/chua-giac-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/chua-giac-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__chua-giac-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/chua-giac-luong | 🟡 MEDIUM | 3 | 0 | 2 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba... Những bức hoành phi, câu đối và đối liễn cổ | Auf den Holzelementen, den liên ba... Horizontaltafeln, Parallelsprüche und alten Stelen | `mistranslation` | Từ 'liên ba' bị bỏ sót nguyên dạng và 'đối liễn cổ' bị dịch sai thành 'alten Stelen' (bia đá cổ). | Dịch 'liên ba' (Holzfriese) và 'đối liễn cổ' (alte Spruchbanner). |
| `en` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba và cửa bảng khoa vẫn còn những mảng chạm khắc với các đề tài bát bửu, tứ linh, tứ thời | On the wooden components, liên ba, and cửa bảng khoa, there remain carved panels with themes of bát bửu, tứ linh, tứ thời | `untranslated_fragment` | Nhiều thuật ngữ kiến trúc và mỹ thuật tiếng Việt ('liên ba', 'cửa bảng khoa', 'bát bửu', 'tứ linh', 'tứ thời') bị bỏ sót nguyên dạng giữa câu tiếng Anh. | Dịch nghĩa tiếng Anh các thuật ngữ: wooden friezes, paneled doors, the Eight Treasures, the Four Sacred Creatures, the Four Seasons. |
| `es` | 🟡 MEDIUM | `blocks[5]` | cùng các vị Dương Phước Pháp, Dương Phước Dã. | junto con los señores Dương Phước Pháp y Dương Phước Đa. | `wrong_proper_noun` | Sai tên nhân vật lịch sử địa phương: 'Dương Phước Dã' bị đổi thành 'Dương Phước Đa'. | junto con los señores Dương Phước Pháp y Dương Phước Dã. |
| `es` | 🟡 MEDIUM | `blocks[8]` | chạm khắc với các đề tài bát bửu, tứ linh, tứ thời | tallados con temas de bát bửu, tứ linh, tứ thời | `untranslated_fragment` | Các thuật ngữ văn hóa tiếng Việt ('bát bửu', 'tứ linh', 'tứ thời') bị bỏ sót nguyên dạng giữa câu tiếng Tây Ban Nha. | tallados con temas de los Ocho Tesoros, los Cuatro Animales Sagrados, las Cuatro Estaciones |
| `fr` | 🟡 MEDIUM | `blocks[8]` | Trên các cấu kiện gỗ, liên ba và cửa bảng khoa... Những bức hoành phi, câu đối và đối liễn cổ | Sur les éléments en bois, les liên ba... Les tableaux horizontaux, les sentences parallèles et les anciennes stèles | `mistranslation` | Từ 'liên ba' bị bỏ sót nguyên dạng và 'đối liễn cổ' bị dịch sai thành 'anciennes stèles' (bia đá cổ). | Dịch 'liên ba' (frises en bois) và dịch 'đối liễn cổ' thành 'bannières/sentences parallèles anciennes'. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Chùa có nguồn gốc từ thời Lê Trung Hưng. | 寺はレ朝中兴期に起源を持ちます。 | `mixed_script` | Dùng chữ Hán giản thể '兴' (Trung Quốc) thay vì chữ Kanji Nhật '興' trong '中興'. | 寺はレ朝中興期に起源を持ちます。 |
| `ja` | 🟡 MEDIUM | `blocks[8]` | Những bức hoành phi, câu đối và đối liễn cổ | 古い横額、対聯、対聯は | `repetition` | Lặp từ '対聯、対聯' liền nhau. | 古い横額や対聯は |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phong Thái, thành phố Huế... hiện thuộc phường Phong Thái | 후에시 퐁타이坊... 현재 퐁타이坊에 속하게 되었습니다. | `mixed_script` | Trộn chữ Hán '坊' vào giữa văn bản tiếng Hàn. | 후에시 퐁타이동... 현재 퐁타이동에 속하게 되었습니다. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Sau đó, chùa được chuyển về xóm Phước Tự ở đầu làng | 之后，寺被迁至村头靠近蒲江的福 tự 巷。 | `mixed_script` | Trộn chữ Hán và từ tiếng Việt 'tự' trong '福 tự 巷'. | 之后，寺被迁至村头靠近蒲江的福寺巷。 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa có nguồn gốc từ thời Lê Trung Hưng. Các tư liệu về di tích cho biết tiền thân của chùa được dựng tại xứ Cồn Bệ, khu | 该寺起源于黎中兴时期。遗迹资料显示，寺的前身建在古村中心的Cồn Bệ地区。之后，寺被迁至村头靠近蒲江的福 tự 巷。地方资料显示，寺的迁移和建造过程有村民的贡献，其中包括黄氏票（Hoàng Thị Phiếu）女士以及杨福法（Dương | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: 该寺起源于黎中兴时期。遗迹资料显示，寺的前身建在古村中心的Cồn, Bệ地区。之后，寺被迁至村头靠近蒲江的福 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `de` | 🔵 LOW | `blocks[7]` | mái lợp ngói liệt. | und ein Dach mit liệt-Ziegeln. | `untranslated_fragment` | Từ tiếng Việt 'liệt' bị để nguyên không giải thích. | ...und ein Dach mit flachen Traditionalschindeln (liệt-Ziegeln). |
| `en` | 🔵 LOW | `blocks[7]` | sử dụng hệ khung gỗ truyền thống và mái lợp ngói liệt. | using a traditional wooden frame system and a roof covered with liệt tiles. | `untranslated_fragment` | Từ tiếng Việt 'liệt' trong 'ngói liệt' bị để nguyên giữa câu tiếng Anh không giải thích. | ...covered with flat traditional clay tiles (ngói liệt). |
| `es` | 🔵 LOW | `blocks[11]` | Trong sân chùa còn có một cây sứ cổ | En el patio de la pagoda también hay un antiguo árbol de sứ | `untranslated_fragment` | Từ tiếng Việt 'sứ' (cây hoa sứ/đại) bị để nguyên giữa câu tiếng Tây Ban Nha. | En el patio de la pagoda también hay un antiguo árbol de frangipani |
