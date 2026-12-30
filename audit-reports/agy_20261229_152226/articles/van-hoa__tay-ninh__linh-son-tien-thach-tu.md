# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/linh-son-tien-thach-tu`

- **Route:** `/van-hoa/tay-ninh/linh-son-tien-thach-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/linh-son-tien-thach-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__linh-son-tien-thach-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/linh-son-tien-thach-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | Tòa Thánh Tây Ninh, Chùa Cẩm Phong, Chùa Pháp Bảo, Chùa Hiệp Long, Long Châu Phước Trung Tự | (Chỉ có 10 headings và 17 blocks thay vì 15 và 22) | `array_length_mismatch` | Thiếu 5 phần tử cuối ở mục Địa điểm gần đây: Tòa Thánh Tây Ninh, Chùa Cẩm Phong, Chùa Pháp Bảo, Chùa Hiệp Long, Long Châu Phước Trung Tự. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `ko` | 🟠 HIGH | `headings[10], blocks[18]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `mistranslation_cultural_term` | Dịch 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '성당' (nhà thờ Công giáo). | Sửa thành '떠이닌 성좌'. |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hòa Đồng / Chùa Thiền Lâm / Chùa Bảo Pháp | Hòa Đồng寺 / Thiền Lâm寺 / Bảo Pháp寺 | `mixed_script_untranslated` | Tên 3 chùa trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật '寺'. | Phiên âm katakana đồng nhất: ホアドン寺, ティエンラム寺, バオファップ寺. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Linh Sơn Tiên Thạch Tự, còn gọi là Chùa Bà, Chùa Phật hay Chùa Thượng | 린선띠엔탁뜨는 바 사찰, 프엣 사찰 또는 트엉 사찰이라고도 불리며 | `mistranslation_transliteration` | Phiên âm sai 'Chùa Phật' thành '프엣 사찰' (phát âm không khớp với 'Phật'). | Sửa '프엣 사찰' thành '펏 사찰' hoặc '불교 사찰'. |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hòa Đồng / Chùa Thiền Lâm / Chùa Bảo Pháp | Hòa Đồng 사찰 / Thiền Lâm 사찰 / Bảo Pháp 사찰 | `mixed_script_untranslated` | Tên 3 chùa trộn chữ Latin có dấu tiếng Việt với tiếng Hàn '사찰'. | Phiên âm tiếng Hàn đồng nhất: 호아동 사찰, 티엔럼 사찰, 바오팝 사찰. |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hòa Đồng / Chùa Thiền Lâm / Chùa Bảo Pháp | Hòa Đồng寺 / Thiền Lâm寺 / Bảo Pháp寺 | `mixed_script_untranslated` | Tên 3 chùa trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺'. | Dịch sang tiếng Trung đồng nhất: 和同寺, 禅林寺, 宝法寺. |
