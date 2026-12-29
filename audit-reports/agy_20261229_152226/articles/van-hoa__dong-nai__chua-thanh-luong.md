# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-thanh-luong`

- **Route:** `/van-hoa/dong-nai/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-thanh-luong | 🟠 HIGH | 3 | 3 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `untranslated_term` | Sót động từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh (cũng lặp lại ở blocks[15]). **→ Gợi ý:** Sửa thành 'Nguyễn Hữu Cảnh Temple'. |
| `fr` | 🟠 HIGH | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai, là một trong những ngôi chùa cổ tại Biên Hòa... | Le Vieux Pagode Thanh Lương est situé dans le quartier Biên Hoà... et est l'un des anciens pagodes de Biên Hòa... | `grammar` | Sai giống danh từ 'pagode' (giống cái) xuyên suốt các đoạn blocks[5,7,8,10,11,12]: 'Le Vieux Pagode', 'est situé', 'l'un des anciens pagodes', 'fondé', 'lié', 'du pagode'. **→ Gợi ý:** Đổi toàn bộ về giống cái: 'La Vieille Pagode', 'située', 'l'une des anciennes pagodes', 'fondée', 'liée', 'de la pagode'. |
| `fr` | 🟠 HIGH | `description` | Thanh Lương Cổ Tự là một trong những ngôi chùa cổ kính bậc nhất Biên Hòa với niên đại từ năm 1684. | Le Vieux Pagode Thanh Lương est l'un des plus anciens pagodes de Biên Hòa, datant de 1684. | `grammar` | Sai giống danh từ: 'pagode' là giống cái (la pagode), nhưng dùng mạo từ và tính từ giống đực ('Le Vieux Pagode', 'l'un des plus anciens pagodes', 'Situé', 'le pagode'). **→ Gợi ý:** Sửa thành 'La Vieille Pagode Thanh Lương est l'une des plus anciennes pagodes de Biên Hòa... Située... la pagode...'. |
| `fr` | 🟠 HIGH | `headings[2]` | Chùa Thanh Lương – Dấu ấn ngôi cổ tự hơn ba thế kỷ ở Biên Hòa | Pagode Thanh Lương – Empreinte d'un vieux pagode de plus de trois siècles à Biên Hòa | `grammar` | Sai giống danh từ 'pagode' (giống cái): dùng 'un vieux pagode' (cũng lặp lại ở blocks[4]). **→ Gợi ý:** Sửa thành 'd'une vieille pagode'. |
| `ja` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và trộn Latin có dấu với chữ Hán '祠' (cũng lặp lại ở blocks[15]). **→ Gợi ý:** Sửa thành 'グエン・フー・カイン廟' hoặc '阮有鏡祠'. |
| `ko` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và tên riêng chưa phiên âm trong tiếng Hàn (cũng lặp lại ở blocks[15]). **→ Gợi ý:** Sửa thành '응우옌 흐우 까인 사당'. |
| `zh` | 🟠 HIGH | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `untranslated_term` | Sót chữ tiếng Việt 'thờ' và trộn Latin có dấu với chữ Hán '庙' (cũng lặp lại ở blocks[15]). **→ Gợi ý:** Dịch sang Hán tự '阮有镜庙'. |
| `ja` | 🟡 MEDIUM | `headings[8]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). **→ Gợi ý:** Sửa thành 'オン寺（七府古廟）'. |
| `ja` | 🟡 MEDIUM | `headings[9]` | Chùa Đại Giác | Đại Giác寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[17]). **→ Gợi ý:** Sửa thành 'ダイギアック寺' hoặc '大覚寺'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Thanh Lương Cổ Tự tọa lạc tại phường Biên Hoà, tỉnh Đồng Nai... | 타인르엉 고사는 동나이성 비엔호아坊에 위치하며... | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. **→ Gợi ý:** Sửa '비엔호아坊' thành '비엔호아 동' hoặc '비엔호아 방'. |
| `zh` | 🟡 MEDIUM | `headings[8]` | Chùa Ông - Thất Phủ Cổ Miếu | Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). **→ Gợi ý:** Dịch sang Hán tự '关帝庙 - 七府古庙'. |
| `zh` | 🟡 MEDIUM | `headings[9]` | Chùa Đại Giác | Đại Giác寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[17]). **→ Gợi ý:** Dịch sang Hán tự '大觉寺'. |
