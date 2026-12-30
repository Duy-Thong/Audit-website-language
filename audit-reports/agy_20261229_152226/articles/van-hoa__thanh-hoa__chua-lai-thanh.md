# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-lai-thanh`

- **Route:** `/van-hoa/thanh-hoa/chua-lai-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-lai-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-lai-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 3 | 0 | 1 | 2 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 3 | 0 | 1 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-lai-thanh | 🟡 MEDIUM | 3 | 0 | 1 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | Đền thờ An Dương Vương | `untranslated_nearby_place` | Tên địa điểm gần đây chưa được dịch sang tiếng Đức. | An-Dương-Vương-Tempel |
| `en` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | thờ An Dương Vương Temple | `leftover_vietnamese_word` | Sót động từ tiếng Việt 'thờ' trong tên tiếng Anh. | An Dương Vương Temple |
| `es` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | Đền thờ An Dương Vương | `untranslated_nearby_place` | Tên địa điểm gần đây chưa được dịch sang tiếng Tây Ban Nha. | Templo de An Dương Vương |
| `fr` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | Đền thờ An Dương Vương | `untranslated_nearby_place` | Tên địa điểm gần đây chưa được dịch sang tiếng Pháp. | Temple d'An Dương Vương |
| `ja` | 🟡 MEDIUM | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Tăng Phúc寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | タンフック寺 |
| `ja` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | thờ An Dương Vương祠 | `mixed_script_nearby_place` | Sót chữ 'thờ' và tên tiếng Việt có dấu trộn với chữ Hán '祠'. | アンズオンヴオン祠 |
| `ja` | 🟡 MEDIUM | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Sùng Nghiêm寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Nhật. | スンギエム寺 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Hạc Thành, tỉnh Thanh Hóa | 타인호아성 하억타인坊 라이타인 지역에 자리한 | `mixed_hanja_in_korean` | Lẫn chữ Hán '坊' (phường) trực tiếp trong câu tiếng Hàn. | 타인호아성 학타인 프엉(방) 라이타인 지역에 자리한 |
| `ko` | 🟡 MEDIUM | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Tăng Phúc 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 땅푹 사찰 |
| `ko` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | thờ An Dương Vương 사당 | `mixed_script_nearby_place` | Sót chữ 'thờ' và tên tiếng Việt có dấu trộn với tiếng Hàn '사당'. | 안즈엉브엉 사당 |
| `ko` | 🟡 MEDIUM | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Sùng Nghiêm 사찰 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với tiếng Hàn '사찰'. | 숭응이엠 사찰 |
| `zh` | 🟡 MEDIUM | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Tăng Phúc寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 增福寺 |
| `zh` | 🟡 MEDIUM | `headings[8] / blocks[15]` | Đền thờ An Dương Vương | thờ An Dương Vương庙 | `mixed_script_nearby_place` | Sót chữ 'thờ' và tên tiếng Việt có dấu trộn với chữ Hán '庙'. | 安阳王庙 |
| `zh` | 🟡 MEDIUM | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Sùng Nghiêm寺 | `mixed_script_nearby_place` | Trộn tên tiếng Việt có dấu với chữ Hán '寺' trong tiếng Trung. | 崇严寺 |
| `de` | 🔵 LOW | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Chùa Tăng Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Tăng Phúc |
| `de` | 🔵 LOW | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Chùa Sùng Nghiêm | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Đức. | Pagode Sùng Nghiêm |
| `es` | 🔵 LOW | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Chùa Tăng Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Tăng Phúc |
| `es` | 🔵 LOW | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Chùa Sùng Nghiêm | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Tây Ban Nha. | Pagoda Sùng Nghiêm |
| `fr` | 🔵 LOW | `headings[10] / blocks[17]` | Chùa Tăng Phúc | Chùa Tăng Phúc | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Tăng Phúc |
| `fr` | 🔵 LOW | `headings[9] / blocks[16]` | Chùa Sùng Nghiêm | Chùa Sùng Nghiêm | `untranslated_nearby_place` | Danh từ chung 'Chùa' chưa được dịch sang tiếng Pháp. | Pagode Sùng Nghiêm |
