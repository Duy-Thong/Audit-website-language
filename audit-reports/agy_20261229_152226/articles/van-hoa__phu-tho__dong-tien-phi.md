# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/dong-tien-phi`

- **Route:** `/van-hoa/phu-tho/dong-tien-phi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/dong-tien-phi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__dong-tien-phi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/dong-tien-phi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/dong-tien-phi | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/dong-tien-phi | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | einen Elefanten, der auf dem Rücken eines Löwen hockt | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'voi ngồi trên lưng sư tử'. | einen hockenden Elefanten, der einen Löwen auf dem Rücken trägt |
| `fr` | 🟠 HIGH | `blocks[6]` | hình ông Bụt râu tóc bạc phơ, nét mặt hiền từ | la silhouette du Père Noël à la barbe et aux cheveux blancs | `cultural_term_mistranslation` | Dịch 'ông Bụt' trong hang động văn hóa Việt Nam thành 'Père Noël' (Ông già Noel). | la silhouette d'un Bouddha bienveillant (Ông Bụt) à la barbe et aux cheveux blancs |
| `ja` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 獅子の背に乗る伏せた象 | `mistranslation` | Dịch ngược chủ-bị động: 'voi cõng sư tử' bị dịch thành 'voi cưỡi trên lưng sư tử'. | 背中に獅子を乗せて伏せた象 |
| `ko` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 사자 등에 업힌 코끼리 | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'voi được cõng trên lưng sư tử'. | 등에 사자를 업고 엎드린 코끼리 |
| `zh` | 🟠 HIGH | `blocks[7]` | con voi phục cõng trên lưng sư tử | 狮子背上驮着俯伏的大象 | `mistranslation` | Dịch ngược: 'voi cõng sư tử' bị dịch thành 'sư tử cõng voi'. | 俯伏的大象背上驮着狮子 |
| `en` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | holy water drops dripping from the ceiling | `mistranslation` | 'thánh thót' là từ tượng thanh (tiếng nước nhỏ giọt), bị dịch nhầm thành 'holy' (nước thánh). | melodious water drops dripping from the ceiling |
| `fr` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | gouttes d'eau sacrées tombant une à une de la voûte | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành 'sacrées' (linh thiêng). | gouttes d'eau tombant mélodieusement une à une de la voûte |
| `ja` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | 聖なる水滴が一滴一滴と滴り落ちます | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành '聖なる' (thánh thiện/nước thánh). | 軽やかな音を立てて水滴が一滴一滴と滴り落ちます |
| `zh` | 🟡 MEDIUM | `blocks[7]` | những giọt nước thánh thót từ trên vòm trần nhỏ xuống | 圣水从洞顶一滴一滴地滴落 | `mistranslation` | 'thánh thót' (từ tượng thanh) bị dịch nhầm thành '圣水' (nước thánh). | 水滴叮咚作响地从洞顶一滴一滴地滴落 |
