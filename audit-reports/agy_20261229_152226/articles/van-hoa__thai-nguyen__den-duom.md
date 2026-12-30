# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/den-duom`

- **Route:** `/van-hoa/thai-nguyen/den-duom`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/den-duom
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__den-duom.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/den-duom | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/den-duom | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/den-duom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/den-duom | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/den-duom | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[10]` | một số vị trí thờ tự chỉ có cây hương hoặc bát hương. | certains emplacements de culte ne comportaient qu'un bâton d'encens ou un bol d'encens. | `mistranslation` | Dịch sai thuật ngữ văn hóa: 'cây hương' (bàn thờ/cột hương ngoài trời) bị dịch thành 'bâton d'encens' (nén nhang/que hương). | un autel à encens extérieur ou un brûle-encens |
| `ja` | 🟡 MEDIUM | `blocks[12]` | nếu tính thêm Đền Trình, Ao Chuông Lăn, Giếng Dội và Đền Khuân | ディン寺、アオ・チュオン・ラン、ザン・ゾイ、クアン寺を加えると | `wrong_place_name` | Phiên âm sai tên địa danh: 'Đền Trình' thành 'ディン寺' (nhầm Đền/Đình), 'Giếng Dội' thành 'ザン・ゾイ', 'Đền Khuân' thành 'クアン寺'. | チン祠、アオ・チュオン・ラン、ジエン・ゾイ、クアン祠 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | nếu tính thêm Đền Trình, Ao Chuông Lăn, Giếng Dội và Đền Khuân | 若加上呈祠、Ao Chuông Lăn、Giếng Dội和Khuân祠 | `mixed_language` | Sót các tên riêng tiếng Việt có dấu giữa câu tiếng Trung, đặc biệt 'Khuân祠' trộn trực tiếp Latin có dấu và chữ Hán. | 若加上呈祠、滚钟塘（Ao Chuông Lăn）、回声井（Giếng Dội）和宽祠（Đền Khuân） |
