# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-van-phuoc`

- **Route:** `/van-hoa/an-giang/chua-van-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-van-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-van-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-van-phuoc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-van-phuoc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-van-phuoc | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-van-phuoc | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-van-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | trước đây là xã An Thạnh Trung, huyện Chợ Mới | 此前为新洲县安盛中社 | `mistranslated` | Dịch sai địa danh: huyện Chợ Mới bị dịch thành 新洲县 (huyện Tân Châu). | 此前为新市县（Chợ Mới）安盛中社 |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức Pagoda' \| Chuẩn H1='Van Duc Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `headings[7]` | Nhà thờ Cần Xây | Cần Xây Cathedral | `cultural_term_error` | Nhà thờ Cần Xây là nhà thờ giáo xứ, dịch là Cathedral là sai cấp bậc. | Can Xay Church |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây大聖堂' \| Chuẩn H1='カンサイ教会' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Serey Meang Kolsakor | Serey Meang Kolsakor寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Serey Meang Kolsakor' \| Thực tế='Serey Meang Kolsakor寺' \| Chuẩn H1='セレイ・ミエン・コルサコル寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='ヴァン・ドゥック寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây 대성당' \| Chuẩn H1='껀싸이 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Serey Meang Kolsakor | Serey Meang Kolsakor 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Serey Meang Kolsakor' \| Thực tế='Serey Meang Kolsakor 사찰' \| Chuẩn H1='세레이 메앙 콜사코르 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức 사찰' \| Chuẩn H1='반득사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description` | người dân xung quanh đến chiêm bái và cầu nguyện bình an | 인근 주민들이 참배와 기도을 위해 찾아오는 | `unnatural_phrasing` | Lỗi chính tả tiểu từ tiếng Hàn: dùng '기도을' thay vì '기도를'. | 인근 주민들이 참배와 기도를 위해 찾아오는 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Cần) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Nhà thờ Cần Xây | Cần Xây大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Cần Xây' \| Thực tế='Cần Xây大教堂' \| Chuẩn H1='芹柴教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Vạn, Đức寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Vạn Đức | Vạn Đức寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Vạn Đức' \| Thực tế='Vạn Đức寺' \| Chuẩn H1='万德寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Vạn Phước - An Giang \| Deep Culture | ヴァンフオック寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Vạn Phước - An Giang \| Deep Culture | 반프억 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
