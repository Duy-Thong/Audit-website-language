# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-phap-bao`

- **Route:** `/van-hoa/dong-nai/chua-phap-bao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-phap-bao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-phap-bao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-phap-bao | 🔵 LOW | 2 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-phap-bao | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[10]` | ...tạo nên nét riêng của ngôi chùa tại khu vực phường Phước Tân. | ...프억떤坊 지역에서 이 사원만의 독특한 특징을 만들어냅니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. | Sửa '프억떤坊' thành '프억떤 동' hoặc '프억떤 방'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Pháp Bảo tọa lạc tại phường Phước Tân, tỉnh Đồng Nai. | 파프바오 사원은 동나이성 프억떤坊에 위치합니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. | Sửa '프억떤坊' thành '프억떤 동' hoặc '프억떤 방'. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Pháp Bảo được cố Hòa thượng Thích Chơn Diệu khai sơn vào năm 1972. Chùa thuộc hệ phái Bắc tông, tông phong Lâm Tế v | 파프바오 사원은 1972년 고(故) 틱쩐지에우(Thích Chơn Diệu) 화상이 개산하였습니다. 사원은 북종 계통, 임제 종풍에 속하며 베트남 불교 교단과 국가로부터 사원 시설로 인정받았습니다. | `hanzi_in_ko` | Lẫn chữ Hán (故) trong văn bản tiếng Hàn. | Chuyển chữ Hán (故) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Pháp Bảo được cố Hòa thượng Thích Chơn Diệu khai sơn vào năm 1972. Chùa thuộc hệ phái Bắc tông, tông phong Lâm Tế v | 파프바오 사원은 1972년 고(故) 틱쩐지에우(Thích Chơn Diệu) 화상이 개산하였습니다. 사원은 북종 계통, 임제 종풍에 속하며 베트남 불교 교단과 국가로부터 사원 시설로 인정받았습니다. | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chơn, Diệu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `description` | Chùa Pháp Bảo là cơ sở Phật giáo khang trang tọa lạc tại xã Đại Phước. | 파프바오 사원은 다이프억社에 위치한 웅장한 불교 시설입니다. | `mixed_script` | Trộn chữ Hán (社) trực tiếp vào câu tiếng Hàn thay vì dùng Hangul. | Sửa '다이프억社' thành '다이프억 면' hoặc '다이프억사(Đại Phước)'. |
| `ja` | 🔵 LOW | `headings[7]` | Pháp viện Minh Đăng Quang | ミンドゥアンクアン法院 | `mistranslation` | Phiên âm sai 'Đăng' thành 'ドゥアン' (như Đuâng), đồng thời xuất hiện ở blocks[14]. | Sửa thành 'ミンダンクアン法院'. |
| `ja` | 🔵 LOW | `title` | Chùa Pháp Bảo - Đồng Nai \| Deep Culture | ファップバオ寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Pháp Bảo - Đồng Nai \| Deep Culture | 파프바오 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
