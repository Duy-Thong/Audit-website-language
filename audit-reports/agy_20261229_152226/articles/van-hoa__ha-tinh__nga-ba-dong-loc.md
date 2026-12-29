# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/nga-ba-dong-loc`

- **Route:** `/van-hoa/ha-tinh/nga-ba-dong-loc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/nga-ba-dong-loc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__nga-ba-dong-loc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/nga-ba-dong-loc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 7 | 1 | 6 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 8 | 1 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/nga-ba-dong-loc | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/nga-ba-dong-loc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 第552大隊第4小隊の10人の女性青年突撃隊員の命が奪われました。 | `mistranslation` | 'Đại đội 552' (Company) bị dịch nhầm thành '第552大隊' (Tiểu đoàn 552). | 第552中隊第4小隊 |
| `ko` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 552대대 4소대 소속 10명의 여성 청년돌격대원이 목숨을 잃었습니다. | `mistranslation` | 'Đại đội 552' (중대) bị dịch nhầm thành '552대대' (Tiểu đoàn 552). | 552중대 4소대 |
| `zh` | 🟠 HIGH | `blocks[11]` | 10 nữ thanh niên xung phong thuộc Tiểu đội 4, Đại đội 552. | 猛烈的轰炸夺去了552大队4小队10名女青年突击队员的生命。 | `mistranslation` | 'Đại đội 552' (连/中队) bị dịch nhầm thành '552大队' (Tiểu đoàn 552). | 552连4小队 |
| `zh` | 🟠 HIGH | `headings[10]` | Chùa Hang | 香寺 | `wrong_proper_name` | 'Chùa Hang' bị dịch nhầm thành '香寺' (Chùa Hương). | 岩寺 |
| `en` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá (Thach Dong Tu) Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá (Thach Dong Tu) Pagoda' \| Chuẩn H1='Stone Pagoda (Thach Dong Tu)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Liên | Kim Liên寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên寺' \| Chuẩn H1='金蓮寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng寺' \| Chuẩn H1='大雄寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá寺' \| Chuẩn H1='石寺（石洞寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[22]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả祠 - Quan Hoàng Mười邸 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả祠, Mười邸) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | là địa chỉ đỏ để tưởng niệm, giáo dục truyền thống | 民族の忘れられない年月について学ぶための赤い地址となっています。 | `foreign_word_leakage` | Dùng từ tiếng Trung '地址' (địa chỉ) không tự nhiên trong câu tiếng Nhật. | 民族の忘れられない年月について学ぶための赤い聖地となっています。 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Liên | Kim Liên 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên 사찰' \| Chuẩn H1='김련사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng 사찰' \| Chuẩn H1='대웅사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá 사찰' \| Chuẩn H1='석굴사 (석동사)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | 추아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='추아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[22]` | Đền Cả - Dinh Đô Quan Hoàng Mười | Cả 사당 - Quan Hoàng Mười 저택 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cả, Mười) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Kim Liên | Kim Liên寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Kim Liên' \| Thực tế='Kim Liên寺' \| Chuẩn H1='金莲寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Đại Hùng | Đại Hùng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đại Hùng' \| Thực tế='Đại Hùng寺' \| Chuẩn H1='大雄寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đá寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Chùa Đá (Thạch Động Tự) | Đá寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Đá (Thạch Động Tự)' \| Thực tế='Đá寺' \| Chuẩn H1='石寺（石洞寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Ngã ba Đồng Lộc - Hà Tĩnh \| Deep Culture | 동록 삼거리 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
