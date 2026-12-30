# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-cua-ong`

- **Route:** `/van-hoa/quang-ninh/den-cua-ong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-cua-ong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-cua-ong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-cua-ong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-cua-ong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-cua-ong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-cua-ong | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-cua-ong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-cua-ong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-cua-ong | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[7]` | tứ linh Long, Ly, Quy, Phụng | las cuatro criaturas sagradas: Dragón, Fénix, Tortuga y Ave Fénix | `mistranslation` | Dịch nhầm 'Ly' (Kỳ lân) thành 'Fénix', khiến 'Fénix' bị lặp lại 2 lần ('Fénix... y Ave Fénix'). | Dragón, Qilin (Unicornio), Tortuga y Ave Fénix |
| `ko` | 🟠 HIGH | `headings[3], blocks[6], blocks[8]` | kho tượng cổ đặc sắc / 34 pho tượng lớn nhỏ | 독특한 고대 불상 보관소 / 크고 작은 불상 34기 | `cultural_mistranslation` | Đền Cửa Ông thờ các nhân vật lịch sử/thần linh, không phải chùa; dịch 'tượng cổ/pho tượng' thành '불상' (tượng Phật) là sai ngữ nghĩa. | 고대 조각상 / 크고 작은 조각상(또는 신상) 34기 |
| `zh` | 🟠 HIGH | `headings[2], blocks[4], blocks[5], blocks[9], blocks[10], blocks[12]` | Hưng Nhượng Vương Trần Quốc Tảng | 兴让王陈国巘 | `wrong_name` | Nhầm lẫn nghiêm trọng tên nhân vật lịch sử: dịch 'Trần Quốc Tảng' (con thứ ba) thành '陈国巘' (Trần Quốc Nghiễn - con cả). | 兴让王陈国𠺫 |
| `ko` | 🟡 MEDIUM | `description, blocks[5]` | phường Cửa Ông | 꾸어옹坊 | `mixed_script` | Trộn chữ Hán '坊' vào câu tiếng Hàn thay vì dùng '동' hoặc '방'. | 꾸어옹동 (또는 꾸어옹방) |
| `zh` | 🟡 MEDIUM | `blocks[12]` | ra miếu Vườn Nhãn | 迎接到椰园庙 | `wrong_name` | Dịch sai 'Vườn Nhãn' (vườn nhãn/long nhãn) thành '椰园' (vườn dừa). | 龙眼园庙 (或 桂圆园庙) |
