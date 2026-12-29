# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/thanh-co-son-tay`

- **Route:** `/van-hoa/ha-noi/thanh-co-son-tay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/thanh-co-son-tay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__thanh-co-son-tay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 7 | 0 | 7 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/thanh-co-son-tay | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/thanh-co-son-tay | 🟠 HIGH | 6 | 1 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/thanh-co-son-tay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[9], blocks[17]` | Đình Thổ Tang | 土江亭 | `wrong_proper_name` | Dịch sai địa danh 'Thổ Tang' thành '土江' (Thổ Giang). | Đổi thành '土唐亭' hoặc 'Thổ Tang亭'. |
| `en` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng Communal House' \| Chuẩn H1='Tay Dang Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến Pagoda' \| Chuẩn H1='Chu Quyen Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm Village | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại nguyên dạng trong cụm tiếng Anh 'cổ Đường Lâm Village'. | Đổi thành 'Đường Lâm Ancient Village'. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng亭' \| Chuẩn H1='タイダン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến寺' \| Chuẩn H1='チュア・チュー・クエン' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[4]` | Thành cổ Sơn Tây là một trong số ít thành lũy quân sự thời Nguyễn còn bảo tồn tương đối nguyên vẹn ở Việt Nam, tọa lạc t | ソンタイ古城は、ベトナムで比較的原形を保って保存されている数少ない阮朝時代の軍事要塞の一つであり、ハノイ市ソンタイ街区に位置している。この建造物は明命帝の治世下、1822年に建設され、タンロン王都の西における重要な行政・軍事・防衛の中心地と | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (xứ, Đoài）特有の素材であるラテライト（紅土）を主に用いて建てられた、ベトナムでは珍しい軍事要塞でもある。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | Không chỉ có giá trị về lịch sử và kiến trúc, Thành cổ Sơn Tây còn gắn liền với vùng văn hóa xứ Đoài, nơi lưu giữ nhiều | ソンタイ古城は、歴史的・建築的価値だけでなく、多くの遺跡、祭り、伝統的文化価値を保持する西部地方（xứ Đoài）の文化圏とも結びついている。現在、この遺跡は、軍事史、阮朝時代の城塞建築、そしてソンタイ市街の形成過程に関する重要な研究拠点で | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (ソンタイ古城は、歴史的・建築的価値だけでなく、多くの遺跡、祭り、伝統的文化価値を保持する西部地方（xứ, Đoài）の文化圏とも結びついている。現在、この遺跡は、軍事史、阮朝時代の城塞建築、そしてソンタイ市街の形成過程に関する重要な研究拠点であると同時に、ハノイを代表する観光地でもある。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại và ghép trực tiếp với hậu tố tiếng Nhật '村'. | Đổi thành 'ドゥオンラム古村' hoặc 'Đường Lâm古村'. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng 정자 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng 정자' \| Chuẩn H1='떠이당 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến 사찰' \| Chuẩn H1='추 꾸옌 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Sơn Tây, thành phố Hà Nội | 하노이시 선떠이坊에 위치해 있습니다. | `mixed_script` | Trộn ký tự Hán tự '坊' trực tiếp vào giữa câu tiếng Hàn (Hangul). | Thay '선떠이坊' bằng '선떠이방' hoặc '선떠이동'. |
| `ko` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm 마을 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại nguyên dạng trong cụm tiếng Hàn. | Đổi thành '드엉럼 고대 마을' hoặc 'Đường Lâm 고대 마을'. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng古亭 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đằng古亭) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Đình Tây Đằng | Tây Đằng古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Tây Đằng' \| Thực tế='Tây Đằng古亭' \| Chuẩn H1='西藤亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Quyến寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Chu Quyến | Chu Quyến寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Chu Quyến' \| Thực tế='Chu Quyến寺' \| Chuẩn H1='朱娟寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[5], blocks[13]` | Làng cổ Đường Lâm | cổ Đường Lâm村 | `untranslated_fragment` | Từ tiếng Việt 'cổ' bị sót lại và ghép với chữ Hán '村'. | Đổi thành '唐林古村'. |
| `ko` | 🔵 LOW | `title` | Thành cổ Sơn Tây - Hà Nội \| Deep Culture | 선떠이 고성 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
