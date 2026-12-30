# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/den-ba-trieu`

- **Route:** `/van-hoa/thanh-hoa/den-ba-trieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/den-ba-trieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__den-ba-trieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/den-ba-trieu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 3 | 2 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | Anordnung „innen geschlossen, außen offen“ | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành 'Anordnung „nội công ngoại quốc“ (innen 工-förmig, außen 國-förmig)'. |
| `en` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | an architectural layout of "inner public, outer private" | `cultural_term_mistranslation` | Dịch sai nghĩa thuật ngữ kiến trúc 'nội công ngoại quốc' (hình chữ Công 工 bên trong, chữ Quốc 國 bên ngoài). | Sửa thành '"nội công ngoại quốc" (inner 工-shaped, outer 國-shaped) architectural layout'. |
| `es` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | disposición arquitectónica de "interior cerrado, exterior abierto" | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành 'disposición arquitectónica "nội công ngoại quốc" (interior en forma de 工, exterior en forma de 國)'. |
| `es` | 🟠 HIGH | `blocks[11]` | trong đó Hậu cung là nơi thờ Bà Triệu và song thân | y el Harén Posterior es el lugar donde se venera a Bà Triệu y a sus padres | `cultural_term_mistranslation` | Dịch sai thuật ngữ tôn giáo 'Hậu cung' thành 'Harén Posterior' (hậu cung/phòng phi tần). | Sửa thành 'el Santuario Posterior'. |
| `fr` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | une composition architecturale « intérieur fermé, extérieur ouvert » | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành '« nội công ngoại quốc » (plan en forme de 工 à l'intérieur et de 國 à l'extérieur)'. |
| `ja` | 🟠 HIGH | `headings[2], blocks[4], blocks[12]` | xứ Thanh | チュオン地方 | `wrong_proper_name` | Dịch sai địa danh: 'xứ Thanh' (Thanh Hóa) bị dịch nhầm thành 'チュオン地方'. | Sửa thành 'タインホア地方' (hoặc 'タイン地方'). |
| `zh` | 🟠 HIGH | `headings[14], blocks[21]` | Chùa Thanh Hà | 清化寺 | `wrong_proper_name` | Dịch sai tên địa danh: 'Thanh Hà' bị dịch nhầm thành '清化' (Thanh Hóa). | Sửa thành '清河寺'. |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Tăng Phúc寺 / Sùng Nghiêm寺 / Trúc Lâm Hàm Rồng禅寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán. | Dịch/phiên âm đồng nhất: 'タンフック寺', 'スンギエム寺', 'チュック・ラム・ハムロン禅寺'. |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Tăng Phúc 사찰 / Sùng Nghiêm 사찰 / Trúc Lâm Hàm Rồng 선사 | `untranslated_or_mixed_hangul` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với tiếng Hàn. | Phiên âm Hangul đồng nhất: '땅푹 사찰', '숭응이엠 사찰', '쭉럼 함롱 선사'. |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Tăng Phúc寺 / Sùng Nghiêm寺 / Trúc Lâm Hàm Rồng禅院 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán. | Dịch sang chữ Hán: '增福寺', '崇严寺', '含龙竹林禅院'. |
| `de` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Chùa', 'Thiền viện') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagode Tăng Phúc', 'Pagode Sùng Nghiêm', 'Zen-Kloster Trúc Lâm Hàm Rồng'. |
| `es` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Chùa', 'Thiền viện') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagoda Tăng Phúc', 'Pagoda Sùng Nghiêm', 'Monasterio Zen Trúc Lâm Hàm Rồng'. |
| `fr` | 🔵 LOW | `headings[7..9], blocks[14..16]` | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | Chùa Tăng Phúc / Chùa Sùng Nghiêm / Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Chùa', 'Thiền viện') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagode Tăng Phúc', 'Pagode Sùng Nghiêm', 'Monastère zen Trúc Lâm Hàm Rồng'. |
