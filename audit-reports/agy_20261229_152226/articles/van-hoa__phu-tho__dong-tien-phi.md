# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/dong-tien-phi`

- **Route:** `/van-hoa/phu-tho/dong-tien-phi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/dong-tien-phi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__dong-tien-phi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dong-tien-phi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | einen Elefanten, der auf dem Rücken eines Löwen hockt | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'voi ngồi trên lưng sư tử'. | einen hockenden Elefanten, der einen Löwen auf dem Rücken trägt |
| `es` | 🟠 HIGH | `headings, blocks` | 12 headings / 18 blocks (8 địa điểm gần đây) | 7 headings / 13 blocks (chỉ có 3 địa điểm gần đây) | `array_length_mismatch` | Thiếu 5 địa điểm gần đây cuối cùng trong cả headings và blocks: Làng cổ Sơn Vi, Chùa Tây Phương, Làng cổ Đường Lâm, Đình Tây Đằng, Thành cổ Sơn Tây. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `fr` | 🟠 HIGH | `blocks[6]` | hình ông Bụt râu tóc bạc phơ, nét mặt hiền từ | la silhouette du Père Noël à la barbe et aux cheveux blancs | `cultural_term_mistranslation` | Dịch 'ông Bụt' trong hang động văn hóa Việt Nam thành 'Père Noël' (Ông già Noel). | la silhouette d'un Bouddha bienveillant (Ông Bụt) à la barbe et aux cheveux blancs |
| `ja` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 獅子の背に乗る伏せた象 | `mistranslation` | Dịch ngược chủ-bị động: 'voi cõng sư tử' bị dịch thành 'voi cưỡi trên lưng sư tử'. | 背中に獅子を乗せて伏せた象 |
| `ko` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 사자 등에 업힌 코끼리 | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'voi được cõng trên lưng sư tử'. | 등에 사자를 업고 엎드린 코끼리 |
| `zh` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 狮子背上驮着俯伏的大象 | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'sư tử cõng voi'. | 俯伏的大象背上驮着狮子 |
| `en` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | holy water drops dripping from the ceiling | `mistranslation` | 'thánh thót' là từ tượng thanh (tiếng nước nhỏ giọt), bị dịch nhầm thành 'holy' (nước thánh). | melodious water drops dripping from the ceiling |
| `fr` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | gouttes d'eau sacrées tombant une à une de la voûte | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành 'sacrées' (linh thiêng). | gouttes d'eau tombant mélodieusement une à une de la voûte |
| `ja` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | 聖なる水滴が一滴一滴と滴り落ちます | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành '聖なる' (thánh thiện/nước thánh). | 軽やかな音を立てて水滴が一滴一滴と滴り落ちます |
| `ja` | 🟡 MEDIUM | `headings[4..6], blocks[10..12]` | Đền Thượng Bồng Lai / Đền Lăng Sương / Chùa Khánh | Thượng Bồng Lai祠 / Lăng Sương祠 / Khánh寺 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (祠, 寺) trong phần Địa điểm gần đây. | 蓬萊上殿 / ラン・スオン祠 / カイン寺 |
| `ko` | 🟡 MEDIUM | `headings[4..6], blocks[10..12]` | Đền Thượng Bồng Lai / Đền Lăng Sương / Chùa Khánh | Thượng Bồng Lai 사당 / Lăng Sương 사당 / Khánh 사찰 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với Hangul trong phần Địa điểm gần đây. | 트엉봉라이 사당 / 랭스엉 사당 / 카인 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | 圣水从洞顶一滴一滴地滴落 | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành '圣水' (nước thánh). | 水滴叮咚作响地从洞顶一滴一滴地滴落 |
| `zh` | 🟡 MEDIUM | `headings[4..6], blocks[10..12]` | Đền Thượng Bồng Lai / Đền Lăng Sương / Chùa Khánh | Thượng Bồng Lai庙 / Lăng Sương庙 / Khánh寺 | `mixed_script_untranslated` | Tên địa danh tiếng Việt có dấu trộn lẫn với chữ Hán (庙, 寺) trong phần Địa điểm gần đây. | 蓬莱上庙 / 陵霜祠 / 庆寺 |
| `ko` | 🔵 LOW | `headings[9], blocks[14]` | Làng cổ Đường Lâm | 동라암 고대 마을 | `wrong_proper_noun` | Phiên âm sai 'Đường Lâm' thành '동라암'. | 드엉럼 고촌 |
