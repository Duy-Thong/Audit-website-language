# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-khai-nam`

- **Route:** `/van-hoa/thanh-hoa/chua-khai-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-khai-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-khai-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-khai-nam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-khai-nam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-khai-nam | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-khai-nam | 🔵 LOW | 4 | 0 | 0 | 4 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-khai-nam | 🟡 MEDIUM | 5 | 0 | 1 | 4 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-khai-nam | 🔵 LOW | 3 | 0 | 0 | 3 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[14]` | của vùng đất xứ Thanh. | 为守护乂安之地传统信仰和文化价值贡献力量。 | `wrong_place_name` | Dịch sai địa danh 'xứ Thanh' (Thanh Hóa) thành '乂安之地' (Nghệ An). | 为守护清化之地传统信仰和文化价值贡献力量。 |
| `de` | 🟡 MEDIUM | `blocks[13]` | Khép lại nhịp sống bên ngoài, bước vào không gian chùa là hương trầm cùng những âm thanh quen thuộc... | Hinter dem geschäftigen Leben draußen lässt man beim Betreten der Pagode den Duft von Weihrauch ... hinter sich | `mistranslation` | Dịch sai nghĩa thành 'bỏ lại mùi hương trầm phía sau' khi bước vào chùa. | Beim Betreten der Pagode empfangen einen der Duft von Weihrauch und die vertrauten Klänge... |
| `ja` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thanh Hà | Thanh Hà寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | タインハー寺 |
| `ja` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Minh | Khải Minh寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | カイミン寺 |
| `ja` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên祠 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '祠' trong tiếng Nhật. | コーティエン廟 |
| `ko` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thanh Hà | Thanh Hà 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 타인하 사원 |
| `ko` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Minh | Khải Minh 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 카이민 사원 |
| `ko` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên 사당 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사당'. | 꼬띠엔 사당 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | chùa Khải Nam (Khải Nam Tự) | 凯南寺（凯南 tự） | `leftover_vietnamese_word` | Sót từ tiếng Việt 'tự' chưa dịch trong ngoặc đơn tiếng Trung. | 凯南寺（Khải Nam Tự） hoặc 凯南寺 |
| `zh` | 🟡 MEDIUM | `headings[10] / blocks[19]` | Chùa Thanh Hà | Thanh Hà寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 清河寺 |
| `zh` | 🟡 MEDIUM | `headings[8] / blocks[17]` | Chùa Khải Minh | Khải Minh寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 启明寺 |
| `zh` | 🟡 MEDIUM | `headings[9] / blocks[18]` | Đền Cô Tiên | Cô Tiên庙 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '庙' trong tiếng Trung. | 姑仙庙 |
| `de` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thanh Hà | Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Thanh Hà |
| `de` | 🔵 LOW | `headings[15] / blocks[24]` | Thiền viện Trúc Lâm Hàm Rồng | Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Danh từ chung 'Thiền viện' chưa được dịch sang tiếng Đức. | Zen-Kloster Trúc Lâm Hàm Rồng |
| `de` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Minh | Chùa Khải Minh | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Khải Minh |
| `de` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Đức. | Tempel der Fee Cô Tiên |
| `es` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thanh Hà | Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Thanh Hà |
| `es` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Minh | Chùa Khải Minh | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Khải Minh |
| `es` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Tây Ban Nha. | Templo Cô Tiên |
| `fr` | 🔵 LOW | `headings[10] / blocks[19]` | Chùa Thanh Hà | Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Thanh Hà |
| `fr` | 🔵 LOW | `headings[15] / blocks[24]` | Thiền viện Trúc Lâm Hàm Rồng | Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Danh từ chung 'Thiền viện' chưa được dịch sang tiếng Pháp. | Monastère Zen Trúc Lâm Hàm Rồng |
| `fr` | 🔵 LOW | `headings[8] / blocks[17]` | Chùa Khải Minh | Chùa Khải Minh | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Khải Minh |
| `fr` | 🔵 LOW | `headings[9] / blocks[18]` | Đền Cô Tiên | Đền Cô Tiên | `untranslated_nearby_place` | Danh từ chung 'Đền' chưa được dịch sang tiếng Pháp. | Temple de Cô Tiên |
