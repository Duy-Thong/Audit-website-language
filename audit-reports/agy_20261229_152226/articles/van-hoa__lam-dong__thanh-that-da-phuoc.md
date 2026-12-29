# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/thanh-that-da-phuoc`

- **Route:** `/van-hoa/lam-dong/thanh-that-da-phuoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/thanh-that-da-phuoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__thanh-that-da-phuoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/thanh-that-da-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/thanh-that-da-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/thanh-that-da-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/thanh-that-da-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/thanh-that-da-phuoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/thanh-that-da-phuoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/thanh-that-da-phuoc | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[7], blocks[16]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | Nhầm 'Dinh' (palacio/mansión) thành 'Đình' (casa comunal). | Palacio I Bảo Đại |
| `fr` | 🟡 MEDIUM | `h1, title, blocks[4..10]` | Thánh thất Đa Phước | Saint-Siège de Đa Phước | `terminology_error` | 'Thánh thất' là cơ sở thờ tự Cao Đài địa phương, nhưng bị dịch thành 'Saint-Siège' (Tòa Thánh), trùng với 'Tòa Thánh Tây Ninh' (Saint-Siège de Tây Ninh) trong cùng đoạn. | Temple caodaïste de Đa Phước |
| `es` | 🔵 LOW | `blocks[5], blocks[6], blocks[9]` | Tòa Thánh Tây Ninh | el Santo Sede de Tây Ninh | `grammar_error` | Sai giống ngữ pháp tiếng Tây Ban Nha: 'Sede' là danh từ giống cái nên phải dùng 'la Santa Sede'. | la Santa Sede de Tây Ninh |
