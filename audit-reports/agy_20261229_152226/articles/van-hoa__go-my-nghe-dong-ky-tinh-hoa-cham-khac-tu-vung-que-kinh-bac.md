# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac`

- **Route:** `/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/go-my-nghe-dong-ky-tinh-hoa-cham-khac-tu-vung-que-kinh-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 20/21, headings 4/5 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 20/21, headings 4/5 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `title` | Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc - Bắc Ninh | 동끼 목공예 - 경북 지방에서 전해 내려온 조각의 정수 - 박닌 | `wrong_place_name` | Dịch nhầm địa danh 'Kinh Bắc' (vùng Kinh Bắc Việt Nam) thành '경북' (tỉnh Gyeongsangbuk-do của Hàn Quốc) ở title, h1 và headings[0]. | Sửa '경북' thành '낀박(Kinh Bắc)' như trong thân bài. |
| `zh` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 20/21, headings 4/5 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 20/21, headings 4/5 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `en` | 🟡 MEDIUM | `blocks[8]` | Các sản phẩm tiêu biểu của làng nghề gồm sập gụ, tủ chè... | Typical products of the craft village include gilded wooden beds, tea cabinets... | `mistranslation` | Dịch 'sập gụ' (sập làm bằng gỗ gụ) thành 'gilded wooden beds' (giường gỗ mạ/thếp vàng), sai chất liệu đặc trưng. | Sửa thành 'gu wood platform beds' hoặc 'mahogany/sindora wooden platform beds'. |
| `ja` | 🟡 MEDIUM | `title` | Gỗ mỹ nghệ Đồng Kỵ - tinh hoa chạm khắc từ vùng quê Kinh Bắc - Bắc Ninh | 同帰の木彫工芸 - 京北の田園地帯から受け継がれる彫刻の精髄 - バクニン省 | `wrong_place_name` | Dịch sai Hán Việt 'Đồng Kỵ' thành '同帰' (Đồng Quy), đồng thời không nhất quán với 'ドンチー' trong thân bài (vốn cũng phiên âm sai từ Kỵ thành チー). | Thống nhất dùng phiên âm 'ドンキ' (hoặc Hán tự '同騎') ở title, h1 và toàn bài. |
| `ko` | 🟡 MEDIUM | `blocks[9]` | Các sản phẩm tiêu biểu của làng nghề gồm sập gụ, tủ chè... hệ thống khung gỗ lim... | 마을의 대표 제품으로는 꾸러침대, 차장... 정교하게 새겨진 자단 목재 골조... | `mistranslation` | 'sập gụ' bị dịch thành từ vô nghĩa '꾸러침대', và 'gỗ lim' (thiết mộc) bị dịch nhầm thành '자단 목재' (gỗ trắc/tử đàn). | Sửa '꾸러침대' thành '구(Gụ)나무 평상' và '자단 목재' thành '림(Lim)나무/철목'. |
