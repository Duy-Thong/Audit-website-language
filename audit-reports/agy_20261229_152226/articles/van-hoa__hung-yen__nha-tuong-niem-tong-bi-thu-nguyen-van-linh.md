# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh`

- **Route:** `/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__nha-tuong-niem-tong-bi-thu-nguyen-van-linh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/nha-tuong-niem-tong-bi-thu-nguyen-van-linh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[5]` | được xây dựng theo hình thức kiến trúc nhà thờ truyền thống của vùng đồng bằng Bắc Bộ. | in der traditionellen Architekturform des Gemeindehauses des nördlichen Deltas errichtet wurde. | `cultural_term` | 'Nhà thờ truyền thống' bị dịch nhầm thành 'Gemeindehaus' (đình làng). | in der traditionellen Architekturform der traditionellen Ahnenhalle des nördlichen Deltas errichtet wurde. |
| `en` | 🟡 MEDIUM | `blocks[5]` | được xây dựng theo hình thức kiến trúc nhà thờ truyền thống của vùng đồng bằng Bắc Bộ. | built in the traditional architectural style of a communal house of the Northern Delta region. | `cultural_term` | 'Nhà thờ truyền thống' (nhà thờ/từ đường) bị dịch nhầm thành 'communal house' (đình làng). | built in the traditional architectural style of an ancestral worship hall of the Northern Delta region. |
| `fr` | 🟡 MEDIUM | `blocks[5]` | được xây dựng theo hình thức kiến trúc nhà thờ truyền thống của vùng đồng bằng Bắc Bộ. | construite selon la forme architecturale de la maison communale traditionnelle du delta du Nord. | `cultural_term` | 'Nhà thờ truyền thống' bị dịch nhầm thành 'maison communale' (đình làng). | construite selon la forme architecturale de la maison de culte traditionnelle du delta du Nord. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | kết cấu mái bằng gỗ lim | ライム材の屋根構造 | `mistranslation` | 'Gỗ lim' (ironwood) bị dịch nhầm thành 'ライム材' (gỗ chanh/gỗ đoạn, do nhầm từ 'lim' với 'lime'). | 鉄木（リム材）の屋根構造 |
| `ja` | 🟡 MEDIUM | `headings[11]` | Đền Phù Ủng | フーウン寺 | `cultural_term` | 'Đền' bị dịch sai thành '寺' (chùa Phật giáo) thay vì '祠' hoặc '廟'. Lỗi tương tự ở blocks[20]. | フーウン祠 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | hệ thống cửa thượng song hạ bản | 상하문(上河下板) 형식의 문 체계 | `character_error` | Chú thích chữ Hán '(上河下板)' sai chữ '河' (sông) cho 'thượng song hạ bản' (trên chấn song, dưới ván). | 상송하판(上欞下板) 형식의 문 체계 |
| `zh` | 🔵 LOW | `blocks[5]` | hệ thống cửa thượng song hạ bản | 以及上板下板门窗系统 | `mistranslation` | 'Thượng song hạ bản' (trên chấn song, dưới ván) bị dịch thành '上板下板' (trên ván dưới ván). | 以及上棂下板门窗系统 |
