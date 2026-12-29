# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-pho-minh`

- **Route:** `/van-hoa/ninh-binh/chua-pho-minh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-pho-minh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-pho-minh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-pho-minh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-pho-minh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-pho-minh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-pho-minh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `description, blocks[4], blocks[5], blocks[6], blocks[7], blocks[9], blocks[10], blocks[11], blocks[12]` | Chùa Phổ Minh, còn gọi là Chùa Tháp... | Le pagode Phổ Minh, également appelé Pagode de la Tour... | `grammar_error` | Sai giống danh từ tiếng Pháp: 'pagode' là giống cái ('la pagode ... appelée'), nhưng toàn bài dùng giống đực 'le pagode / du pagode / au pagode'. | La pagode Phổ Minh, également appelée Pagode de la Tour... |
| `es` | 🟡 MEDIUM | `blocks[10]` | một trong “An Nam Tứ Đại Khí” nổi tiếng của Đại Việt | uno de los famosos "Cuatro Grandes Objetos de Đại Việt" | `proper_noun_error` | Sửa tên cụm danh từ lịch sử 'An Nam Tứ Đại Khí' thành 'Đại Việt' (bỏ mất 'An Nam'). | "Cuatro Grandes Tesoros de An Nam" de Đại Việt |
| `es` | 🟡 MEDIUM | `description, blocks[4]` | Chùa Phổ Minh, còn gọi là Chùa Tháp | La Pagoda Phổ Minh, también llamada Pagoda del Templo | `mistranslation` | 'Chùa Tháp' (Pagoda de la Estupa / de la Torre) bị dịch sai thành 'Pagoda del Templo'. | Pagoda de la Estupa (o Pagoda de la Torre) |
| `zh` | 🟡 MEDIUM | `headings[6], blocks[16]` | Phủ Giầy | 府鞋遗迹群 | `proper_noun_error` | Dịch máy theo nghĩa đen chữ 'Giầy' thành '鞋' (giày dép) trong tên di tích 'Phủ Giầy'. | 府街 (hoặc 府ầy) |
