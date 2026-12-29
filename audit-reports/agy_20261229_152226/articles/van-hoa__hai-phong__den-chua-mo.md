# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/den-chua-mo`

- **Route:** `/van-hoa/hai-phong/den-chua-mo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/den-chua-mo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__den-chua-mo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/den-chua-mo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/den-chua-mo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/den-chua-mo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[3], blocks[6], blocks[7]` | tiếng mõ gọi người / sử dụng tiếng mõ làm hiệu lệnh | Historical Legend of the Drum Calling People / used the sound of the drum | `mistranslation` | Dịch sai "tiếng mõ" (wooden fish / wooden clapper) thành "drum" (cái trống). **→ Gợi ý:** the Wooden Clapper Calling People / the sound of the wooden clapper |
| `de` | 🟡 MEDIUM | `blocks[11]` | gồm 5 gian tiền đường, 5 gian đại bái và 2 gian hậu cung hình chuôi vồ. | und 5 Joche Tiền đường, 5 Joche Đại bái und 2 Joche Hậu cung in Form eines Pfannenstiels umfasst. | `untranslated_term` | Để sót từ tiếng Việt (Tiền đường, Đại bái, Hậu cung) và dịch "chuôi vồ" thành "Pfannenstiel" (cán chảo). **→ Gợi ý:** und 5 Joche der Vorhalle, 5 Joche der Haupthalle und 2 Joche des hinteren Heiligtums in Hammerstielform umfasst. |
| `fr` | 🟡 MEDIUM | `blocks[11]` | gồm 5 gian tiền đường, 5 gian đại bái và 2 gian hậu cung hình chuôi vồ. | comprenant 5 travées de tiền đường, 5 travées de đại bái et 2 travées de hậu cung en forme de manche de poêle. | `untranslated_term` | Để sót từ tiếng Việt (tiền đường, đại bái, hậu cung) và dịch "chuôi vồ" thành "manche de poêle" (cán chảo). **→ Gợi ý:** comprenant 5 travées de salle antérieure, 5 de grande salle et 2 de sanctuaire arrière en forme de manche de maillet. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | そして瓢箪型の2間の後宮から成っています。 | `mistranslation` | Dịch sai "hình chuôi vồ" (kiểu kiến trúc chuôi vồ) thành "瓢箪型" (hình quả bầu). **→ Gợi ý:** そして木槌の柄型の2間の後宮から成っています。 |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Vĩnh Đình / Chùa Nhân Trai | Vĩnh Đình寺 / Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (寺). **→ Gợi ý:** ヴィン・ディン寺 / ニャンチャイ寺 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | 그리고 초롱 모양의 2칸 후궁으로 구성되어 있습니다. | `mistranslation` | Dịch sai "hình chuôi vồ" thành "초롱 모양" (hình chiếc đèn lồng). **→ Gợi ý:** 그리고 망치 자루 모양의 2칸 후궁으로 구성되어 있습니다. |
| `ko` | 🟡 MEDIUM | `headings[14], blocks[21]` | Chùa Dư Hàng | 즈하당 사원 | `proper_noun_typo` | Phiên âm sai tên chùa "Dư Hàng" thành "즈하당" (thừa âm "다"). **→ Gợi ý:** 즈항 사원 |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Vĩnh Đình / Chùa Nhân Trai | Vĩnh Đình 사찰 / Nhân Trai 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với Hangul. **→ Gợi ý:** 빈딘 사원 / 년짜이 사원 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | 2 gian hậu cung hình chuôi vồ. | 和2间呈鱼尾形的后宫。 | `mistranslation` | Dịch sai "hình chuôi vồ" thành "鱼尾形" (hình đuôi cá). **→ Gợi ý:** 和2间呈木槌柄形的后宫。 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | tọa lạc tại xã Nghi Dương, thành phố Hải Phòng. | 位于海防市宜阳县社。 | `mistranslation` | Thêm chữ "县" (huyện) không có trong bản Việt (xã Nghi Dương). **→ Gợi ý:** 位于海防市宜阳社。 |
| `zh` | 🟡 MEDIUM | `description, headings[2], blocks[4,5,8,9,10,11,12]` | Đền Chùa Mõ / Đền Mõ / Chùa Mõ | Mõ庙寺 / Mõ庙 / Mõ寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Mõ) với chữ Hán (庙寺) trong khi title và h1 dùng "莫寺". **→ Gợi ý:** 莫庙寺 / 莫庙 / 莫寺 |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Vĩnh Đình / Chùa Nhân Trai | Vĩnh Đình寺 / Nhân Trai寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (寺). **→ Gợi ý:** 永亭寺 / 仁斋寺 |
