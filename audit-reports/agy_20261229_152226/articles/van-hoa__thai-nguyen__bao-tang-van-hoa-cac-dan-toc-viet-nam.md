# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam`

- **Route:** `/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__bao-tang-van-hoa-cac-dan-toc-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/bao-tang-van-hoa-cac-dan-toc-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `title, description, h1, headings[0], blocks[2,4,6,16,18]` | Bảo tàng Văn hóa các Dân tộc Việt Nam | Vietnam Museum of Ethnology | `wrong_entity_name` | 'Vietnam Museum of Ethnology' là tên của Bảo tàng Dân tộc học Việt Nam (tại Hà Nội), gây nhầm lẫn nghiêm trọng với Bảo tàng Văn hóa các Dân tộc Việt Nam (tại Thái Nguyên). | Museum of Cultures of Vietnam's Ethnic Groups |
| `ko` | 🟡 MEDIUM | `blocks[11]` | với cây đa, giếng nước và mái đình | 뽕나무, 우물, 정자 지붕이 있는 | `mistranslation` | 'cây đa' (banyan tree) bị dịch nhầm thành '뽕나무' (cây dâu tằm). | 반얀나무, 우물, 정자 지붕이 있는 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Phan Đình Phùng, tỉnh Thái Nguyên | 타이응우옌성 판딘풍坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn thay vì dịch sang Hangul. | 타이응우옌성 판딘풍동 |
| `zh` | 🟡 MEDIUM | `blocks[11]` | từ nhà rông Tây Nguyên đến những dấu ấn văn hóa của các cộng đồng Nam Đảo | 从西原的 communal house（nhà rông）到南岛语系共同体的文化印记 | `mixed_language` | Lọt cụm từ tiếng Anh 'communal house' vào giữa câu tiếng Trung. | 从西原的公共高脚屋（nhà rông）到南岛语系共同体的文化印记 |
| `es` | 🔵 LOW | `blocks[9,10]` | từ vùng đồng bằng, trung du đến miền núi / vùng đồng bằng và trung du Bắc Bộ | desde las llanuras y el midland hasta las montañas / región de llanura y midland del Norte | `mixed_language` | Dùng từ tiếng Anh 'midland' trong văn bản tiếng Tây Ban Nha. | tierras medias (hoặc región intermedia) |
| `ja` | 🔵 LOW | `blocks[4,7,8,9,10,12,13,14,15,17,18]` | hiện vật | 資料品 | `unnatural_terminology` | '資料品' không phải từ tiếng Nhật tự nhiên cho 'hiện vật' bảo tàng. | 展示品 hoặc 遺物 / 収蔵品 |
| `zh` | 🔵 LOW | `blocks[12]` | như hát then, đàn tính, múa dân gian | 如 then 唱、tính 琴、民间舞蹈 | `untranslated_term` | 'then' và 'tính' để chữ Latin không dấu giữa câu tiếng Trung. | 如天唱（hát then）、丁琴（đàn tính）、民间舞蹈 |
