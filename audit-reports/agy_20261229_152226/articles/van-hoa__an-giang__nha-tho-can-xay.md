# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/nha-tho-can-xay`

- **Route:** `/van-hoa/an-giang/nha-tho-can-xay`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/nha-tho-can-xay
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__nha-tho-can-xay.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/nha-tho-can-xay | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/nha-tho-can-xay | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/nha-tho-can-xay | 🟠 HIGH | 5 | 1 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/nha-tho-can-xay | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/nha-tho-can-xay | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/nha-tho-can-xay | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/nha-tho-can-xay | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[7]` | thuộc Giáo xứ Năng Gù, địa phận Nam Vang | 남방 교구 소속 나응구 교구의 | `mistranslated` | Dịch nhầm địa danh Nam Vang (Phnom Penh) thành '남방' (phương Nam). | 프놈펜(남방) 교구 소속 나응구 교구의 |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức Pagoda' \| Chuẩn H1='Van Duc Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='ヴァン・ドゥック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang博物館 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang博物館' \| Chuẩn H1='アンザン博物館' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức 사찰' \| Chuẩn H1='반득사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang 박물관' \| Chuẩn H1='안장 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='万德寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Bảo tàng An Giang | An Giang博物馆 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng An Giang' \| Thực tế='An Giang博物馆' \| Chuẩn H1='安江博物馆' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Giáo xứ Cần Xây có nguồn gốc từ một họ đạo do cha sở Năng Gù Collot thành lập, ban đầu là nhà thờ nhánh của Họ Chắc Cà Đ | 芹柴堂区源于由本堂神父Năng Gù Collot创立的一个教友团体，最初是隶属于Năng Gù堂区、南旺教区Chắc Cà Đao教友团体的分支教堂。1961年，该团体被分离为龙川教区下属的教友团体，随后升格为芹柴堂区，以圣母升天为主保。 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (芹柴堂区源于由本堂神父Năng, Collot创立的一个教友团体，最初是隶属于Năng, Gù堂区、南旺教区Chắc, Đao教友团体的分支教堂。1961年，该团体被分离为龙川教区下属的教友团体，随后升格为芹柴堂区，以圣母升天为主保。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Nhà thờ Cần Xây - An Giang \| Deep Culture | カンサイ教会 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Nhà thờ Cần Xây - An Giang \| Deep Culture | 껀싸이 성당 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
