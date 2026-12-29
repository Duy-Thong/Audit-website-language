# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-long-phuoc`

- **Route:** `/van-hoa/gia-lai/chua-long-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-long-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-long-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-long-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-long-phuoc | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-long-phuoc | 🟠 HIGH | 10 | 2 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-long-phuoc | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-long-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[12]` | một điểm dừng chân để tìm hiểu thêm về sự giao thoa | 교차를 더 알아볼 수 있는 들러리입니다. | `mistranslation` | Dịch nhầm "điểm dừng chân" (nơi ghé thăm) thành "들러리" (người làm nền / phù dâu, phù rể). | 교차를 더 알아볼 수 있는 방문지입니다. |
| `ko` | 🟠 HIGH | `headings[13], blocks[22]` | Chùa Tịnh Quang | 뚜이프억 사원 | `wrong_place_name` | "Chùa Tịnh Quang" bị dịch nhầm thành "뚜이프억 사원" (Chùa Tuy Phước). | 정광 사원 (hoặc 띤꽝 사원) |
| `en` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Lòng Sông | Lòng Sông Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông Cathedral' \| Chuẩn H1='Lòng Sông Church' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hiển Nam' \| Thực tế='Hiển Nam寺' \| Chuẩn H1='ヒエンナム寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Lòng Sông | Lòng Sông大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông大聖堂' \| Chuẩn H1='ロンソン教会' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Minh' \| Thực tế='Phổ Minh寺' \| Chuẩn H1='普明寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hiển Nam' \| Thực tế='Hiển Nam 사찰' \| Chuẩn H1='히엔남 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Lòng Sông | Lòng Sông 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông 대성당' \| Chuẩn H1='롱송 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Minh' \| Thực tế='Phổ Minh 사찰' \| Chuẩn H1='포민 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Gắn với quá trình gìn giữ võ học tại đây là Hòa thượng Thích Hạnh Hòa cùng các thế hệ kế thừa. Chùa cũng được nhắc đến v | 이곳에서 무학을 지켜온 과정에는 틱하인호아 스님과 그를 이은 여러 세대가 함께했습니다. 사원은 또한 Lục tướng tằng vương phổ minh binh thư chiêu pháp 와 Tây Sơn bí k | `en_phrase_in_ko` | Lẫn cụm chữ Latin/tiếng Anh (minh binh) trong văn bản tiếng Hàn. | Kiểm tra và dịch sang tiếng Hàn nếu không phải tên riêng cần giữ. |
| `ko` | 🟡 MEDIUM | `blocks[8]` | Gắn với quá trình gìn giữ võ học tại đây là Hòa thượng Thích Hạnh Hòa cùng các thế hệ kế thừa. Chùa cũng được nhắc đến v | 이곳에서 무학을 지켜온 과정에는 틱하인호아 스님과 그를 이은 여러 세대가 함께했습니다. 사원은 또한 Lục tướng tằng vương phổ minh binh thư chiêu pháp 와 Tây Sơn bí k | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lục, tướng, tằng, vương, phổ, thư, Sơn, tướng, mộ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hiển) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hiển Nam | Hiển Nam寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hiển Nam' \| Thực tế='Hiển Nam寺' \| Chuẩn H1='显南寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Nhà thờ Lòng Sông | Lòng Sông大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Lòng Sông' \| Thực tế='Lòng Sông大教堂' \| Chuẩn H1='泷江教堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phổ) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phổ Minh | Phổ Minh寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phổ Minh' \| Thực tế='Phổ Minh寺' \| Chuẩn H1='普明寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Chùa Long Phước - Gia Lai \| Deep Culture | ロンフオック寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Long Phước - Gia Lai \| Deep Culture | 롱프억 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
