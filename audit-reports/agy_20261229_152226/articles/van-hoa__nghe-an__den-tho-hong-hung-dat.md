# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-tho-hong-hung-dat`

- **Route:** `/van-hoa/nghe-an/den-tho-hong-hung-dat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-tho-hong-hung-dat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-tho-hong-hung-dat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-tho-hong-hung-dat | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `h1` | Đền thờ Hồng Hưng Dật | 호흥주옌 사당 | `proper_noun_error` | Phiên âm sai tên nhân vật 'Hồ Hưng Dật' thành '호흥주옌' (Dật bị chuyển thành Duyên) xuyên suốt cả bài. | 호흥젓 사당 |
| `ja` | 🟡 MEDIUM | `blocks[16]` | lễ khánh thành lăng mộ và lễ giỗ Đức Nguyên tổ Hồ Hưng Dật | 陵墓の落成式と徳源公ホー・フン・ザットの命日祭を開催し | `mistranslation` | Dịch sai danh xưng 'Đức Nguyên tổ' (vị thủy tổ) thành '徳源公' (Đức Nguyên Công). | 陵墓の落成式と始祖ホー・フン・ザットの命日祭を開催し |
