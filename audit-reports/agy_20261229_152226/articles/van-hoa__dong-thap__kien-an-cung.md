# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/kien-an-cung`

- **Route:** `/van-hoa/dong-thap/kien-an-cung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/kien-an-cung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__kien-an-cung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/kien-an-cung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/kien-an-cung | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/kien-an-cung | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/kien-an-cung | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/kien-an-cung | 🔵 LOW | 2 | 0 | 0 | 2 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/kien-an-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/kien-an-cung | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc Pagoda' \| Chuẩn H1='Huong Sa Dec Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc寺' \| Chuẩn H1='サデックのフオン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc 사찰' \| Chuẩn H1='사덱 흐엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 타인르엉 사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='타인르엉 사' \| Chuẩn H1='타인르엉 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Kiến An Cung gồm ba gian, với gian giữa là điện thờ, hai bên trước đây lần lượt dành cho hoạt động tập hiền và giáo dục | 끼엔안궁은 세 칸으로 구성되어 있으며, 가운데 칸은 제당이고 양쪽 칸은 과거에 각각 집현과 자녀 교육 활동을 위해 사용되었습니다. 전체 건축물은 '공(工)'자 형태로 배치되어 있습니다. 특히 지붕 구조가 3층으로 되 | `hanzi_in_ko` | Lẫn chữ Hán (工) trong văn bản tiếng Hàn. | Chuyển chữ Hán (工) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hương, Đéc寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Hương Sa Đéc | Hương Sa Đéc寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hương Sa Đéc' \| Thực tế='Hương Sa Đéc寺' \| Chuẩn H1='沙沥香寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tổ đình Phước Lâm | Tổ đình Phước Lâm | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tổ, đình, Phước) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[21]` | Chùa Thanh Lương | 清涼寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清涼寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🔵 LOW | `blocks[5]` | Công trình được cộng đồng người Hoa gốc Phúc Kiến xây dựng | L'édifice a été construit par la communauté chinoise d'origine Phúc Kiến | `untranslated_term` | Uses Vietnamese exonym 'Phúc Kiến' instead of standard French 'Fujian' (also in blocks[10]). | Replace 'Phúc Kiến' with 'du Fujian'. |
| `fr` | 🔵 LOW | `blocks[8]` | các đòn tay được ráp mộng rồi truyền lực xuống những cột gỗ tròn. | les pannes sont assemblées à tenons et mortaises puis transmises aux colonnes en bois rond. | `grammar` | Missing subject/noun for 'transmises': grammatically says purlins are transmitted to columns rather than loads/forces. | Use 'et transmettent la charge aux colonnes en bois rond'. |
| `ja` | 🔵 LOW | `title` | Kiến An Cung - Đồng Tháp \| Deep Culture | 建安宮 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Kiến An Cung - Đồng Tháp \| Deep Culture | 끼엔안궁 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
