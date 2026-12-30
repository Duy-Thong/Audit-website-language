# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/ban-vat`

- **Route:** `/van-hoa/son-la/ban-vat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/ban-vat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__ban-vat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/ban-vat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/ban-vat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/ban-vat | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/ban-vat | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/ban-vat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/ban-vat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/ban-vat | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[5]` | Bản Vặt là điểm du lịch cộng đồng của người Thái tại phường Mộc Châu, tỉnh Sơn La | 板瓦是山罗省木州县泰族的社区旅游景点 | `mistranslation` | Dịch sai đơn vị hành chính: 'phường Mộc Châu' bị dịch thành '木州县' (huyện Mộc Châu). | Sửa 「木州县」 thành 「木州坊」. |
| `zh` | 🟡 MEDIUM | `description` | hiện thuộc phường Mộc Châu, tỉnh Sơn La. | 现属山罗省木州县。 | `mistranslation` | Dịch sai đơn vị hành chính: 'phường Mộc Châu' (cấp phường) bị dịch thành '木州县' (huyện Mộc Châu). | Sửa 「木州县」 thành 「木州坊」. |
| `es` | 🔵 LOW | `description, blocks[5]` | phường Mộc Châu, tỉnh Sơn La | comuna de Moc Chau, provincia de Son La | `mistranslation` | 'phường' (ward/barrio) bị dịch thành 'comuna' (thường dùng cho cấp xã). | Đổi 'comuna de Moc Chau' thành 'barrio de Moc Chau'. |
