# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/to-dinh-phuoc-lam`

- **Route:** `/van-hoa/dong-thap/to-dinh-phuoc-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/to-dinh-phuoc-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__to-dinh-phuoc-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/to-dinh-phuoc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc Pagoda' \| Chuẩn H1='Huong Sa Dec Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc寺' \| Chuẩn H1='サデックのフオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc 사찰' \| Chuẩn H1='사덱 흐엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 타인르엉 사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='타인르엉 사' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Tổ đình Phước Lâm, chốn Tổ bên rạch Muồng với hơn hai thế kỷ truyền thừa | 무옹 개울가의 조정, 푸옥람 - 2세기 이상 전승된 조사(祖師)의 도량 | `hanzi_in_ko` | Lẫn chữ Hán (師祖) trong văn bản tiếng Hàn. | Chuyển chữ Hán (師祖) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Theo sử liệu của tổ đình, năm 1836, Tổ Thanh Lợi tiến hành trùng kiến chùa; đến năm 1873, Tổ Minh Trử tiếp tục xây dựng | 조정의 사료에 따르면, 1836년 조사 타인러이가 사찰을 중건했고, 1873년에는 조사 민쯔가 계속해서 다시 지었습니다. 가장 큰 건설 공사는 1919년 조사 카인후이 시대에 이루어졌으며, 당시 사찰은 남부 전통 양 | `hanzi_in_ko` | Lẫn chữ Hán (畝) trong văn bản tiếng Hàn. | Chuyển chữ Hán (畝) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Bảo tháp chư Tổ và truyền thống Tảo tháp cuối năm | 역대 조사들의 보탑과 연말 소탑(掃塔) 전통 | `hanzi_in_ko` | Lẫn chữ Hán (塔掃) trong văn bản tiếng Hàn. | Chuyển chữ Hán (塔掃) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Kiến An Cung | Kiến An Cung | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Kiến) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc寺' \| Chuẩn H1='沙沥香寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 清涼寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清涼寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `headings[2], blocks[4], blocks[5]` | Tổ đình Phước Lâm, chốn Tổ bên rạch Muồng với hơn hai thế kỷ truyền thừa | 福林祖庭，槟榔渠畔的祖庭，两百余年的传承 | `wrong_place_name` | Dịch sai địa danh 'rạch Muồng' thành '槟榔渠' (kênh/rạch Cau; 'cau' mới là 槟榔, còn 'muồng' là tên cây khác). | Sửa '槟榔渠' thành '芒渠' hoặc giữ nguyên 'Muồng渠'. |
| `ja` | 🔵 LOW | `title` | Tổ đình Phước Lâm - Đồng Tháp \| Deep Culture | フォック・ラム祖庭 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tổ đình Phước Lâm - Đồng Tháp \| Deep Culture | 푸옥람 조정 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
