# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/linh-son-phuoc-trung-tu`

- **Route:** `/van-hoa/tay-ninh/linh-son-phuoc-trung-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/linh-son-phuoc-trung-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__linh-son-phuoc-trung-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/linh-son-phuoc-trung-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings, blocks` | Quan Âm Tự, Núi Bà Đen, Tòa Thánh Tây Ninh, Chùa Thiền Lâm (Chùa Gò Kén), Linh Sơn Tiên Thạch Tự | (Chỉ có 10 headings và 16 blocks thay vì 15 và 21) | `array_length_mismatch` | Thiếu 5 phần tử cuối ở mục Địa điểm gần đây: Quan Âm Tự, Núi Bà Đen, Tòa Thánh Tây Ninh, Chùa Thiền Lâm, Linh Sơn Tiên Thạch Tự. | Bổ sung đủ 5 địa điểm gần đây còn thiếu vào headings và blocks. |
| `ko` | 🟠 HIGH | `headings[12], blocks[18]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `mistranslation_cultural_term` | Dịch 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '성당' (nhà thờ Công giáo). | Sửa thành '떠이닌 성좌'. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Quan Âm | Quan Âm寺 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Quan Âm' với chữ Hán Nhật '寺'. | Sửa thành '観音寺' hoặc 'クアンアム寺'. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Quan Âm | Quan Âm 사찰 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Quan Âm' với tiếng Hàn '사찰'. | Sửa thành '관음 사찰' hoặc '꽌암 사찰'. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Quan Âm | Quan Âm寺 | `mixed_script_untranslated` | Trộn chữ Latin có dấu tiếng Việt 'Quan Âm' với chữ Hán '寺'. | Sửa thành '观音寺'. |
