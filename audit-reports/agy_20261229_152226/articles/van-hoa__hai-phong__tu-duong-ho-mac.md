# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/tu-duong-ho-mac`

- **Route:** `/van-hoa/hai-phong/tu-duong-ho-mac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/tu-duong-ho-mac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__tu-duong-ho-mac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/tu-duong-ho-mac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/tu-duong-ho-mac | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/tu-duong-ho-mac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/tu-duong-ho-mac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[11]` | Di tích hiện còn lưu giữ sắc phong triều Khải Định cùng một số hiện vật thờ tự có giá trị... | El sitio aún conserva un edicto de la Dinastía Khai Dinh junto con algunos objetos de culto valiosos... | `historical_error` | Khải Định was an emperor/reign of the Nguyễn Dynasty, not a separate dynasty ('Dinastía Khai Dinh'). | ...un edicto imperial del reinado de Khải Định... |
| `ko` | 🔵 LOW | `title` | Từ đường họ Mạc - Hải Phòng \| Deep Culture | 막씨 사당 - 하이퐁 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `title` | Từ đường họ Mạc - Hải Phòng \| Deep Culture | 莫朝祠堂 - 海防 \| Deep Culture | `mistranslation` | 'Từ đường họ Mạc' means the Mạc family/clan ancestral hall (莫氏祠堂), not the Mạc Dynasty hall (莫朝祠堂); the hall was built in 1905 for clan ancestors. | 莫氏祠堂 - 海防 \| Deep Culture |
