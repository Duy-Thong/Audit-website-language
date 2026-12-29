# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hai-phong/chua-do`

- **Route:** `/van-hoa/hai-phong/chua-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hai-phong/chua-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hai-phong__chua-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hai-phong/chua-do | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hai-phong/chua-do | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hai-phong/chua-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[8]` | lập thêm hai ngôi miếu bên cạnh chùa để thờ Ngài cùng các vị tướng lĩnh | ont construit deux temples supplémentaires à côté de la pagode pour vénérer Lui et ses généraux | `grammar_error` | Sai ngữ pháp tiếng Pháp khi đặt đại từ 'Lui' sau động từ 'vénérer'; phải dùng đại từ tân ngữ trực tiếp trước động từ. **→ Gợi ý:** pour le vénérer ainsi que ses généraux fidèles |
| `fr` | 🟡 MEDIUM | `description` | Chùa Đỏ là điểm du lịch tâm linh nổi tiếng tại Hải Phòng | Le Pagode Rouge est un site touristique spirituel célèbre à Hải Phòng | `grammar_error` | Danh từ 'pagode' trong tiếng Pháp là giống cái (féminin), dùng mạo từ 'Le' là sai ngữ pháp. **→ Gợi ý:** La Pagode Rouge est un site touristique spirituel célèbre à Hải Phòng |
| `ko` | 🔵 LOW | `headings[12]` | Chùa Dư Hàng | 즈하당 사원 | `wrong_proper_name` | Lỗi chính tả phiên âm tên riêng 'Dư Hàng' thành '즈하당' (thừa âm '다'). **→ Gợi ý:** 즈항 사원 |
