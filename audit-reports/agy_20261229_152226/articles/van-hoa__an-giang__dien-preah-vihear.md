# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/dien-preah-vihear`

- **Route:** `/van-hoa/an-giang/dien-preah-vihear`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/dien-preah-vihear
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__dien-preah-vihear.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/dien-preah-vihear | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/dien-preah-vihear | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/dien-preah-vihear | 🟠 HIGH | 8 | 1 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/dien-preah-vihear | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/dien-preah-vihear | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/dien-preah-vihear | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[11]` | Miếu Bà Chúa Xứ Núi Sam | 사미산 바쭈아쓰 사당 | `mistranslated` | Phiên âm sai tên Núi Sam thành '사미산' (Sami). | 삼산 바쭈아쓰 사당 |
| `zh` | 🟠 HIGH | `headings[10]` | Chùa Ông Bắc (Bắc Đế Miếu) | 北帝庙（关帝庙） | `cultural_term_error` | Nhầm lẫn đối tượng thờ tự: Bắc Đế Miếu bị chú thích thành 关帝庙 (Quan Đế Miếu). | 北帝庙（翁北寺） |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo Pagoda' \| Chuẩn H1='Huynh Dao Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[16]` | Thiền Viện Trúc Lâm An Giang | Trúc Lâm An Giang Zen Monastery | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền Viện Trúc Lâm An Giang' \| Thực tế='Trúc Lâm An Giang Zen Monastery' \| Chuẩn H1='Truc Lam An Giang Zen Monastery' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[17]` | Tây An Cổ Tự | Tay An Ancient Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Tây An Cổ Tự' \| Thực tế='Tay An Ancient Pagoda' \| Chuẩn H1='Tây An Ancient Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[20]` | Chùa Hang | Pagoda Hang | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='Pagoda Hang' \| Chuẩn H1='Pagoda de la Cueva' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo寺' \| Chuẩn H1='フイン・ダオ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Thiền Viện Trúc Lâm An Giang | Trúc Lâm An Giang禅寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền Viện Trúc Lâm An Giang' \| Thực tế='Trúc Lâm An Giang禅寺' \| Chuẩn H1='ティエン・ヴィエン・チュック・ラム・アンザン' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `description` | người dân vùng Bảy Núi tìm đến chiêm bái | ここはバインヌイ山地域の人々が巡礼や参拝 | `mistranslated` | Phiên âm sai địa danh Bảy Núi thành バインヌイ. | ここはバイヌイ（七山）地域の人々が |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo 사찰' \| Chuẩn H1='후인다오 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Thiền Viện Trúc Lâm An Giang | Trúc Lâm An Giang 선사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền Viện Trúc Lâm An Giang' \| Thực tế='Trúc Lâm An Giang 선사' \| Chuẩn H1='티엔비엔 쭉럼 안장' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ, Tự) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm trong khuôn viên chùa Serey Meang Kolsakor | 쩌우 세레이 미앙 꼴사꼬 사찰 경내에 있으며 | `mistranslated` | Từ 'chùa' bị phiên âm sai thành '쩌우' (Châu) và lặp thêm '사찰'. | 세레이 메앙 콜사코르 사찰 경내에 있으며 |
| `ko` | 🟡 MEDIUM | `headings[12]` | Chùa Hang | 축항 사원 | `mistranslated` | Phiên âm sai 'Chùa Hang' thành '축항 사원'. | 항 사원 (동굴 사찰) |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo寺' \| Chuẩn H1='黄道寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Thiền Viện Trúc Lâm An Giang | Trúc Lâm An Giang禅院 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Thiền Viện Trúc Lâm An Giang' \| Thực tế='Trúc Lâm An Giang禅院' \| Chuẩn H1='安江竹林禅院' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Tây An Cổ Tự | Tây An Cổ Tự | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Điện Preah Vihear - An Giang \| Deep Culture | プレアヴィヒア殿 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Điện Preah Vihear - An Giang \| Deep Culture | 프레아 비히어 전당 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
