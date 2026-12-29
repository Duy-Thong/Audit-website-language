# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/lang-sen-que-bac`

- **Route:** `/van-hoa/nghe-an/lang-sen-que-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/lang-sen-que-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__lang-sen-que-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/lang-sen-que-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/lang-sen-que-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/lang-sen-que-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/lang-sen-que-bac | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/lang-sen-que-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/lang-sen-que-bac | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/lang-sen-que-bac | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | nhà cụ Cử nhân Vương Thúc Quý | 부방(副榜) 출신 응엉툭꾸이 선생의 집 | `mistranslation` | Dịch sai học vị 'Cử nhân' thành '부방(副榜)' (Phó bảng) và phiên âm sai họ 'Vương' thành '응엉'. | Sửa thành '거인(Cử nhân) 브엉툭꾸이 선생의 집'. |
| `ja` | 🟡 MEDIUM | `headings[5]` | Địa chỉ đỏ giáo dục truyền thống và điểm hẹn văn hóa quốc gia | 伝統教育の赤い地址と国家の文化の集いの場 | `strange_characters` | Dùng từ tiếng Trung '地址' (địa chỉ) trong câu tiếng Nhật thay vì từ tiếng Nhật tự nhiên. | Sửa '赤い地址' thành '赤い拠点' hoặc '伝統教育の拠点'. |
| `zh` | 🟡 MEDIUM | `title` | Làng Sen Quê Bác - Nghệ An \| Deep Culture | 金莲村（胡伯伯故乡） - 乂安 \| Deep Culture | `proper_noun` | Dịch 'Làng Sen' thành '金莲村' gây nhầm lẫn với xã Kim Liên ('金莲乡'), trong khi thân bài dịch là '莲村'. | Sửa '金莲村' thành '莲村' ở title, h1, headings[0] và blocks[2] cho thống nhất. |
