# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/di-tich-thanh-co-loa`

- **Route:** `/van-hoa/ha-noi/di-tich-thanh-co-loa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/di-tich-thanh-co-loa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__di-tich-thanh-co-loa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/di-tich-thanh-co-loa | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[5], blocks[12]` | Làng rối nước Đào Thục | rối nước Đào Thục Village | `untranslated_term` | Cụm danh từ chung 'rối nước' (water puppetry) bị bỏ sót không dịch giữa cụm tiếng Anh. | Đào Thục Water Puppetry Village |
| `es` | 🟠 HIGH | `blocks[4]` | của thời kỳ tiền – sơ sử Việt Nam. | del período protohistórico y protohistórico de Vietnam. | `mistranslation` | Dịch sai và lặp từ: 'tiền – sơ sử' bị dịch thành 'protohistórico y protohistórico' (thiếu 'prehistórico'). | del período prehistórico y protohistórico de Vietnam. |
| `ja` | 🟠 HIGH | `headings[5], blocks[12]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `untranslated_term` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch và trộn chữ Latin có dấu với chữ Hán (村). | ダオトゥック水上人形劇の村 |
| `ko` | 🟠 HIGH | `headings[5], blocks[12]` | Làng rối nước Đào Thục | rối nước Đào Thục 마을 | `untranslated_term` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch và trộn chữ Latin có dấu với Hangul. | 다오툭 수상인형극 마을 |
| `zh` | 🟠 HIGH | `headings[5], blocks[12]` | Làng rối nước Đào Thục | rối nước Đào Thục村 | `untranslated_term` | Sót cụm từ tiếng Việt 'rối nước' chưa dịch và trộn chữ Latin có dấu với chữ Hán (村). | 桃熟水上木偶村 |
| `de` | 🟡 MEDIUM | `headings[9], blocks[16]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Präsidentenpalast - Mausoleum des Onkels Hô | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) chưa dịch sang tiếng Đức. | Ba-Đình-Platz - Präsidentenpalast - Mausoleum des Onkels Hô |
| `ja` | 🟡 MEDIUM | `headings[6], blocks[13]` | Đền Quán Thánh | Quán Thánh祠 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với chữ Hán (祠). | クアンタイン寺 |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Bạch Mã | Bạch Mã祠 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với chữ Hán (祠). | 白馬殿 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT バーディン広場 - 主席府 - ホー・チ・ミン廟 | `untranslated_term` | Sót chữ viết tắt tiếng Việt 'QT' (Quảng trường) dù phía sau đã dịch là '広場'. | バーディン広場 - 主席府 - ホー・チ・ミン廟 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | thuộc xã Đông Anh, thành phố Hà Nội. | 하노이시 동아인社에 위치합니다. | `mixed_script` | Trộn chữ Hán '社' vào giữa câu tiếng Hàn (Hán lẫn Hàn). | 하노이시 동아인면에 위치합니다. |
| `ko` | 🟡 MEDIUM | `headings[6], blocks[13]` | Đền Quán Thánh | Quán Thánh 사당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với Hangul (사당). | 꽌타인 사원 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Bạch Mã | Bạch Mã 사당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với Hangul (사당). | 백마사 |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[13]` | Đền Quán Thánh | Quán Thánh庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Quán Thánh) với chữ Hán (庙). | 真武观 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Bạch Mã | Bạch Mã庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt (Bạch Mã) với chữ Hán (庙). | 白马祠 |
| `ko` | 🔵 LOW | `title` | Di tích Thành Cổ Loa - Hà Nội \| Deep Culture | 꼴로아 성 유적 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
