# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-hang`

- **Route:** `/van-hoa/hai-phong/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 9 | 0 | 8 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-hang | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-hang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title,h1,headings[0],headings[2],blocks[5]` | Chùa Hang | hang寺 | `untranslated_word_in_sentence` | Từ 'Hang' bị giữ nguyên chữ Latin viết thường lẫn trong câu tiếng Trung ('hang寺', kèm khoảng trắng thừa). | Dịch thống nhất thành '岩寺' hoặc '杭寺'. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long Tower | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long Tower' \| Chuẩn H1='Tuong Long Tower' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[7]` | một nhà sư thường được gọi là sư Bần, người Thiên Trúc | un monje conocido como el monje Bần, originario de Thiên Trúc | `untranslated_word_in_sentence` | Danh từ 'Thiên Trúc' (Ấn Độ cổ) bị giữ nguyên tiếng Việt trong câu tiếng Tây Ban Nha mà không giải thích. | Đổi thành 'originario de la India (Thiên Trúc)' hoặc 'originario de la India'. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Đền Bà Đế | バーデー祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='バーデー祠' \| Chuẩn H1='バー・デー廟' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long塔 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tường) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long塔 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long塔' \| Chuẩn H1='トゥオンロン塔' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Đền Bà Đế | 바데 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='바데 사당' \| Chuẩn H1='바데 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long 탑 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tường) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long 탑 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long 탑' \| Chuẩn H1='뚜옹롱탑' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[2]` | Chùa Hang | 쭈아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='쭈아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Hang, tên chữ là Cốc Tự, tọa lạc tại khu 1, phường Đồ Sơn, thành phố Hải Phòng. Khác với những ngôi chùa được xây d | 쭈아 항은 한자로 꼭 뜨(Cốc Tự)라 하며, 하이퐁시 도선구 1동에 위치합니다. 전통 건축으로 지어진 다른 사찰들과 달리, 쭈아 항은 자연 암석 동굴과 결합된 독특한 천연 사찰입니다. 이곳은 불교가 베트남에 일찍 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (뜨(Cốc, Tự)라) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Gắn với quá trình hình thành Chùa Hang là truyền ngôn có từ rất sớm. Tương truyền, một nhà sư thường được gọi là sư Bần, | 쭈아 항의 형성 과정과 관련된 전설은 매우 이른 시기부터 전해집니다. 전설에 따르면, 번(Bần) 승려로 흔히 불리는 천축국 출신의 승려가 불교를 전파하기 위해 배를 타고 도선 땅에 도착했습니다. 이곳에 머물면서 승 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (번(Bần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Kiến trúc “tiền Phật, hậu Thần” trong lòng núi đá | 암석 산 속의 “전불후신(前佛後神)” 건축 | `hanzi_in_ko` | Lẫn chữ Hán (佛前後神) trong văn bản tiếng Hàn. | Chuyển chữ Hán (佛前後神) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền Bà Đế | 婆帝祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Bà Đế' \| Thực tế='婆帝祠' \| Chuẩn H1='婆帝庙' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Dinh Thự Vua Bảo Đại | Dinh Thự Vua Bảo Đại | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Thự, Bảo, Đại) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long塔 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tường) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Tháp Tường Long | Tường Long塔 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tháp Tường Long' \| Thực tế='Tường Long塔' \| Chuẩn H1='祥龙塔' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🔵 LOW | `blocks[10]` | một số dấu tích đã bị hư hỏng | certains vestiges ont été endommagrés | `grammar_typo` | Lỗi chính tả tiếng Pháp: 'endommagrés' thừa chữ 'r'. | Sửa thành 'endommagés'. |
| `ko` | 🔵 LOW | `title` | Chùa Hang - Hải Phòng \| Deep Culture | 쭈아 항 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
