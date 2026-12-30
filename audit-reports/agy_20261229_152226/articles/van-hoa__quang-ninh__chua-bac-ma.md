# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-bac-ma`

- **Route:** `/van-hoa/quang-ninh/chua-bac-ma`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-bac-ma
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-bac-ma.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-bac-ma | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-bac-ma | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-bac-ma | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-bac-ma | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-bac-ma | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-bac-ma | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-bac-ma | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `blocks[16]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh Pagoda | `missing_text_and_untranslated` | Từ 'Chùa' bị rơi mất và '- quán' còn nguyên tiếng Việt có dấu trong bản tiếng Anh. | Ngoc Thanh Pagoda and Shrine |
| `en` | 🟠 HIGH | `headings[7]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh Pagoda | `missing_text_and_untranslated` | Từ 'Chùa' bị rơi mất và '- quán' còn nguyên tiếng Việt có dấu trong bản tiếng Anh. | Ngoc Thanh Pagoda and Shrine |
| `ja` | 🟠 HIGH | `blocks[16]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép trực tiếp với chữ Hán '寺'. | ゴックタイン寺・観 |
| `ja` | 🟠 HIGH | `headings[7]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép trực tiếp với chữ Hán '寺'. | ゴックタイン寺・観 |
| `ko` | 🟠 HIGH | `blocks[16]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh 사찰 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép với tiếng Hàn '사찰'. | 응옥타인 사찰·관 |
| `ko` | 🟠 HIGH | `headings[7]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh 사찰 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép với tiếng Hàn '사찰'. | 응옥타인 사찰·관 |
| `zh` | 🟠 HIGH | `blocks[16]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép với chữ Hán '寺'. | 玉清寺观 |
| `zh` | 🟠 HIGH | `headings[7]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `mixed_script_and_missing_text` | Mất từ 'Chùa', còn sót tiếng Việt có dấu '- quán Ngọc Thanh' ghép với chữ Hán '寺'. | 玉清寺观 |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Đền An Biên | An Biên祠 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép trực tiếp với chữ Hán '祠'. | アンビエン祠 |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Quỳnh Lâm | Quỳnh Lâm寺 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép trực tiếp với chữ Hán '寺'. | クインラム寺 |
| `ja` | 🟡 MEDIUM | `headings[8]` | Đền An Biên | An Biên祠 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép trực tiếp với chữ Hán '祠'. | アンビエン祠 |
| `ja` | 🟡 MEDIUM | `headings[9]` | Chùa Quỳnh Lâm | Quỳnh Lâm寺 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép trực tiếp với chữ Hán '寺'. | クインラム寺 |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Đền An Biên | An Biên 사당 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép với tiếng Hàn '사당'. | 안비엔 사당 |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Quỳnh Lâm | Quỳnh Lâm 사찰 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép với tiếng Hàn '사찰'. | 꾸인럼 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8]` | Đền An Biên | An Biên 사당 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép với tiếng Hàn '사당'. | 안비엔 사당 |
| `ko` | 🟡 MEDIUM | `headings[9]` | Chùa Quỳnh Lâm | Quỳnh Lâm 사찰 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép với tiếng Hàn '사찰'. | 꾸인럼 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Đền An Biên | An Biên庙 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép với chữ Hán '庙'. | 安边庙 |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Quỳnh Lâm | Quỳnh Lâm寺 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép với chữ Hán '寺'. | 琼林寺 |
| `zh` | 🟡 MEDIUM | `headings[8]` | Đền An Biên | An Biên庙 | `mixed_script` | Sót tên tiếng Việt có dấu 'An Biên' ghép với chữ Hán '庙'. | 安边庙 |
| `zh` | 🟡 MEDIUM | `headings[9]` | Chùa Quỳnh Lâm | Quỳnh Lâm寺 | `mixed_script` | Sót tên tiếng Việt có dấu 'Quỳnh Lâm' ghép với chữ Hán '寺'. | 琼林寺 |
| `de` | 🔵 LOW | `blocks[8]` | trong đó nổi bật là các hình chạm rồng trên đá và bia đá. | darunter insbesondere Drachenreliefs auf Stein und Steinstele. | `grammar` | Danh từ 'Steinstele' dùng số ít không mạo từ thay vì số nhiều 'Steinstelen'. | darunter insbesondere Drachenreliefs auf Stein und Steinstelen. |
