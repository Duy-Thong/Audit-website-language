# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-do`

- **Route:** `/van-hoa/hai-phong/chua-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 7 | 0 | 5 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 5 | 0 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng Museum | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Hải Phòng' \| Thực tế='Hải Phòng Museum' \| Chuẩn H1='Hai Phong Museum' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng Cathedral | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng Cathedral' \| Chuẩn H1='Hai Phong Cathedral' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh Communal House | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh Communal House' \| Chuẩn H1='Hang Kenh Communal House' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[8]` | lập thêm hai ngôi miếu bên cạnh chùa để thờ Ngài cùng các vị tướng lĩnh | ont construit deux temples supplémentaires à côté de la pagode pour vénérer Lui et ses généraux | `grammar_error` | Sai ngữ pháp tiếng Pháp khi đặt đại từ 'Lui' sau động từ 'vénérer'; phải dùng đại từ tân ngữ trực tiếp trước động từ. | pour le vénérer ainsi que ses généraux fidèles |
| `fr` | 🟡 MEDIUM | `description` | Chùa Đỏ là điểm du lịch tâm linh nổi tiếng tại Hải Phòng | Le Pagode Rouge est un site touristique spirituel célèbre à Hải Phòng | `grammar_error` | Danh từ 'pagode' trong tiếng Pháp là giống cái (féminin), dùng mạo từ 'Le' là sai ngữ pháp. | La Pagode Rouge est un site touristique spirituel célèbre à Hải Phòng |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng博物館 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng博物館 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Hải Phòng' \| Thực tế='Hải Phòng博物館' \| Chuẩn H1='ハイフォン博物館' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大聖堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大聖堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng大聖堂' \| Chuẩn H1='ハイフォン大聖堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh亭' \| Chuẩn H1='ハンケン亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng 박물관 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng 박물관 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Hải Phòng' \| Thực tế='Hải Phòng 박물관' \| Chuẩn H1='하이퐁 박물관' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng 대성당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng 대성당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng 대성당' \| Chuẩn H1='하이퐁 주교좌 성당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh 정자 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh 정자' \| Chuẩn H1='딘 항껜' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng博物馆 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Bảo tàng Hải Phòng | Hải Phòng博物馆 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Bảo tàng Hải Phòng' \| Thực tế='Hải Phòng博物馆' \| Chuẩn H1='海防博物馆' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大教堂 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hải) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Nhà thờ Chính tòa Hải Phòng | Chính tòa Hải Phòng大教堂 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Nhà thờ Chính tòa Hải Phòng' \| Thực tế='Chính tòa Hải Phòng大教堂' \| Chuẩn H1='海防主教座堂' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đình Hàng Kênh | Hàng Kênh古亭 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đình Hàng Kênh' \| Thực tế='Hàng Kênh古亭' \| Chuẩn H1='行渠亭' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `headings[12]` | Chùa Dư Hàng | 즈하당 사원 | `wrong_proper_name` | Lỗi chính tả phiên âm tên riêng 'Dư Hàng' thành '즈하당' (thừa âm '다'). | 즈항 사원 |
| `ko` | 🔵 LOW | `title` | Chùa Đỏ - Hải Phòng \| Deep Culture | 쭈아 도 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
