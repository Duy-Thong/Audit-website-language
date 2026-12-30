# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/den-ba-trieu`

- **Route:** `/van-hoa/thanh-hoa/den-ba-trieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/den-ba-trieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__den-ba-trieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/den-ba-trieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/den-ba-trieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/den-ba-trieu | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | Anordnung „innen geschlossen, außen offen“ | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành 'Anordnung „nội công ngoại quốc“ (innen 工-förmig, außen 國-förmig)'. |
| `en` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | an architectural layout of "inner public, outer private" | `cultural_term_mistranslation` | Dịch sai nghĩa thuật ngữ kiến trúc 'nội công ngoại quốc' (hình chữ Công 工 bên trong, chữ Quốc 國 bên ngoài). | Sửa thành '"nội công ngoại quốc" (inner 工-shaped, outer 國-shaped) architectural layout'. |
| `es` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | disposición arquitectónica de "interior cerrado, exterior abierto" | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành 'disposición arquitectónica "nội công ngoại quốc" (interior en forma de 工, exterior en forma de 國)'. |
| `es` | 🟠 HIGH | `blocks[11]` | trong đó Hậu cung là nơi thờ Bà Triệu và song thân | y el Harén Posterior es el lugar donde se venera a Bà Triệu y a sus padres | `cultural_term_mistranslation` | Dịch sai thuật ngữ tôn giáo 'Hậu cung' thành 'Harén Posterior' (hậu cung/phòng phi tần). | Sửa thành 'el Santuario Posterior'. |
| `fr` | 🟠 HIGH | `blocks[10]` | bố cục kiến trúc “nội công ngoại quốc” | une composition architecturale « intérieur fermé, extérieur ouvert » | `cultural_term_mistranslation` | Dịch sai thuật ngữ kiến trúc 'nội công ngoại quốc' thành 'trong đóng, ngoài mở'. | Sửa thành '« nội công ngoại quốc » (plan en forme de 工 à l'intérieur et de 國 à l'extérieur)'. |
| `ja` | 🟠 HIGH | `headings[2], blocks[4], blocks[12]` | xứ Thanh | チュオン地方 | `wrong_proper_name` | Dịch sai địa danh: 'xứ Thanh' (Thanh Hóa) bị dịch nhầm thành 'チュオン地方'. | Sửa thành 'タインホア地方' (hoặc 'タイン地方'). |
