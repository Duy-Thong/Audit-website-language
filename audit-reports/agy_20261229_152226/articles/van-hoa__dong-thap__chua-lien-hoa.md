# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-lien-hoa`

- **Route:** `/van-hoa/dong-thap/chua-lien-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-lien-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-lien-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-lien-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-lien-hoa | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-lien-hoa | 🟡 MEDIUM | 8 | 0 | 7 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-lien-hoa | 🟠 HIGH | 8 | 2 | 6 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-lien-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-lien-hoa | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-lien-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | nơi kênh Chợ Gạo tiếp giáp sông Tiền. | 即新市渠与前江交汇处。 | `sai tên địa danh` | Địa danh 'Chợ Gạo' bị dịch sai thành '新市' (Chợ Mới); lỗi tương tự ở blocks[11] ('旧新市地区'). | Dùng tên đúng '米市渠' / 'Chợ Gạo渠' và '旧米市地区'. |
| `zh` | 🟠 HIGH | `blocks[5]` | gần Vàm Kỳ Hôn, nơi kênh Chợ Gạo tiếp giáp sông Tiền. | 靠近丐屯河口，即新市渠与前江交汇处。 | `sai tên địa danh` | Địa danh 'Vàm Kỳ Hôn' bị dịch sai thành '丐屯河口' (Vàm Cái Đồn); lặp lại ở headings[2], blocks[4], blocks[7]. | Sửa thành '奇婚河口' hoặc 'Vàm Kỳ Hôn'. |
| `de` | 🟡 MEDIUM | `blocks[10]` | trong phẩm Hiện Bửu Tháp của Kinh Diệu Pháp Liên Hoa. | im Kapitel Hiện Bửu Tháp des Lotos-Sutras. | `từ tiếng Việt sót` | Tên phẩm kinh 'Hiện Bửu Tháp' bị giữ nguyên tiếng Việt giữa câu tiếng Đức. | Dịch sang tiếng Đức, ví dụ: 'Erscheinung des Juwelen-Stupa'. |
| `de` | 🟡 MEDIUM | `headings` | Chùa Liên Hoa \| Thông tin \| Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo | Pagode Liên Hoa \| Informationen \| Die 33 m hohe Großstatue von Quán Thế Âm, ausgerichtet zum Tiền-Fluss | `lệch mảng` | Mảng headings tiếng Đức có 14 phần tử so với 13 của tiếng Việt do thừa 1 tiêu đề phụ ở headings[2] (tương ứng blocks[6]). | Đồng bộ mảng headings giữa bản tiếng Việt và bản tiếng Đức. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền Pagoda' \| Chuẩn H1='Hung Thien Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `headings` | Chùa Liên Hoa \| Thông tin \| Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo | Pagoda Lien Hoa \| Información \| Pagoda Lien Hoa, destacada por la estatua de Avalokiteshvara de 33 m de altura junto a Vam Ky Hon | `lệch mảng` | Mảng headings tiếng Tây Ban Nha có 15 phần tử so với 13 của tiếng Việt do thừa 2 tiêu đề phụ ở headings[2] và headings[3] (tương ứng blocks[4] và blocks[6]). | Đồng bộ mảng headings giữa bản tiếng Việt và bản tiếng Tây Ban Nha. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='タインレオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='フン・ティエン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings` | Chùa Liên Hoa \| Thông tin \| Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo | 蓮華寺 \| 詳細情報 \| 蓮華寺、ヴァムキーホンそばの高さ33mの観世音菩薩像が際立つ \| ティエン川に向かう高さ33mの観世音菩薩大像 | `lệch mảng` | Mảng headings tiếng Nhật có 15 phần tử so với 13 của tiếng Việt do thừa 2 tiêu đề phụ ở headings[2] và headings[3] (tương ứng blocks[4] và blocks[6]). | Đồng bộ mảng headings giữa bản tiếng Việt và bản tiếng Nhật. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương 사찰' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền 사찰' \| Chuẩn H1='흥티엔 사찰' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Chùa Liên Hoa, nổi bật với tượng Quán Thế Âm cao 33m bên Vàm Kỳ Hôn | 전장강을 향해 높이 33m의 관세음보살상을 세운 리엔호아 사원 | `dịch sai nghĩa` | Bỏ mất địa danh 'bên Vàm Kỳ Hôn' và đổi thành 'hướng về sông Tiền' (전장강을 향해); lặp lại ở headings[2]. | Sửa thành '끼혼 어귀 옆에 높이 33m의 관세음보살상이 돋보이는 리엔호아 사원'. |
| `ko` | 🟡 MEDIUM | `headings` | Chùa Liên Hoa \| Thông tin \| Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo | 리엔호아 사원 \| 정보 \| 전장강을 향해 높이 33m의 관세음보살상을 세운 리엔호아 사원 \| 전장강을 향해 서 있는 높이 33m의 관세음보살 대불 | `lệch mảng` | Mảng headings tiếng Hàn có 15 phần tử so với 13 của tiếng Việt do thừa 2 tiêu đề phụ ở headings[2] và headings[3] (tương ứng blocks[4] và blocks[6]). | Đồng bộ mảng headings giữa bản tiếng Việt và bản tiếng Hàn. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Lương寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Thanh Lương | Thanh Lương寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Thanh Lương寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hưng, Thiền寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Hưng Thiền | Hưng Thiền寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hưng Thiền' \| Thực tế='Hưng Thiền寺' \| Chuẩn H1='兴禅寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Khu tưởng niệm Nguyễn Sinh Sắc | Khu tưởng niệm Nguyễn Sinh Sắc | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (tưởng, niệm, Nguyễn, Sắc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings` | Chùa Liên Hoa \| Thông tin \| Chánh điện dưới tượng Phật Thích Ca và Phật Đa Bảo | 莲华寺 \| 详细介绍 \| 莲华寺，以位于丐屯河口旁33米高的观世音像而闻名 \| 33米高观世音大像面向前江 | `lệch mảng` | Mảng headings tiếng Trung có 15 phần tử so với 13 của tiếng Việt do thừa 2 tiêu đề phụ ở headings[2] và headings[3] (tương ứng blocks[4] và blocks[6]). | Đồng bộ mảng headings giữa bản tiếng Việt và bản tiếng Trung. |
| `ja` | 🔵 LOW | `title` | Chùa Liên Hoa - Đồng Tháp \| Deep Culture | 蓮華寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Liên Hoa - Đồng Tháp \| Deep Culture | 리엔호아 사원 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
