# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/kien-an-cung`

- **Route:** `/van-hoa/dong-thap/kien-an-cung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/kien-an-cung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__kien-an-cung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/kien-an-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/kien-an-cung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/kien-an-cung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/kien-an-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/kien-an-cung | 🔵 LOW | 2 | 0 | 0 | 2 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/kien-an-cung | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/kien-an-cung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🔵 LOW | `blocks[5]` | Công trình được cộng đồng người Hoa gốc Phúc Kiến xây dựng | L'édifice a été construit par la communauté chinoise d'origine Phúc Kiến | `untranslated_term` | Uses Vietnamese exonym 'Phúc Kiến' instead of standard French 'Fujian' (also in blocks[10]). | Replace 'Phúc Kiến' with 'du Fujian'. |
| `fr` | 🔵 LOW | `blocks[8]` | các đòn tay được ráp mộng rồi truyền lực xuống những cột gỗ tròn. | les pannes sont assemblées à tenons et mortaises puis transmises aux colonnes en bois rond. | `grammar` | Missing subject/noun for 'transmises': grammatically says purlins are transmitted to columns rather than loads/forces. | Use 'et transmettent la charge aux colonnes en bois rond'. |
| `ja` | 🔵 LOW | `title` | Kiến An Cung - Đồng Tháp \| Deep Culture | 建安宮 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Kiến An Cung - Đồng Tháp \| Deep Culture | 끼엔안궁 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
