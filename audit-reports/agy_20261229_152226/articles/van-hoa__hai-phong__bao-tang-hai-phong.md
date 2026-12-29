# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/bao-tang-hai-phong`

- **Route:** `/van-hoa/hai-phong/bao-tang-hai-phong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/bao-tang-hai-phong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__bao-tang-hai-phong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/bao-tang-hai-phong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/bao-tang-hai-phong | 🟠 HIGH | 7 | 1 | 6 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/bao-tang-hai-phong | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/bao-tang-hai-phong | 🟡 MEDIUM | 6 | 0 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/bao-tang-hai-phong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[13]` | Đây là một trong những điểm đến văn hóa, lịch sử đáng chú ý | ここは、港湾都市について学ぶ際に観光客にとって注目すべき文化・歴史的 destinations の一つです。 | `untranslated_word` | Sót từ tiếng Anh 'destinations' chưa dịch trong câu tiếng Nhật. | ここは、港湾都市について学ぶ際に観光客にとって注目すべき文化・歴史的観光地の一つです。 |
| `en` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng Cathedral' \| Chuẩn H1='Hai Phong Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải Pagoda' \| Chuẩn H1='Nam Hai Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng大聖堂' \| Chuẩn H1='ハイフォン大聖堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải寺' \| Chuẩn H1='南海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng寺' \| Chuẩn H1='ズーハン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng 대성당' \| Chuẩn H1='하이퐁 주교좌 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải 사찰' \| Chuẩn H1='남하이 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng 사찰' \| Chuẩn H1='즈하당 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng大教堂' \| Chuẩn H1='海防主教座堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Nam Hải | Nam Hải寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Nam Hải' \| Thực tế='Nam Hải寺' \| Chuẩn H1='南海寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Dư) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Dư Hàng | Dư Hàng寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Dư Hàng' \| Thực tế='Dư Hàng寺' \| Chuẩn H1='余杭寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Hải Phòng - Hải Phòng \| Deep Culture | 하이퐁 박물관 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
