# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-khai-nam`

- **Route:** `/van-hoa/thanh-hoa/chua-khai-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-khai-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-khai-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-khai-nam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-khai-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-khai-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[14]` | của vùng đất xứ Thanh. | 为守护乂安之地传统信仰和文化价值贡献力量。 | `wrong_place_name` | Dịch sai địa danh 'xứ Thanh' (Thanh Hóa) thành '乂安之地' (Nghệ An). | 为守护清化之地传统信仰和文化价值贡献力量。 |
| `de` | 🟡 MEDIUM | `blocks[13]` | Khép lại nhịp sống bên ngoài, bước vào không gian chùa là hương trầm cùng những âm thanh quen thuộc... | Hinter dem geschäftigen Leben draußen lässt man beim Betreten der Pagode den Duft von Weihrauch ... hinter sich | `mistranslation` | Dịch sai nghĩa thành 'bỏ lại mùi hương trầm phía sau' khi bước vào chùa. | Beim Betreten der Pagode empfangen einen der Duft von Weihrauch und die vertrauten Klänge... |
| `zh` | 🟡 MEDIUM | `blocks[5]` | chùa Khải Nam (Khải Nam Tự) | 凯南寺（凯南 tự） | `leftover_vietnamese_word` | Sót từ tiếng Việt 'tự' chưa dịch trong ngoặc đơn tiếng Trung. | 凯南寺（Khải Nam Tự） hoặc 凯南寺 |
