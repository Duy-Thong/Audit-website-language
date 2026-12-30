# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/bao-tang-hung-vuong`

- **Route:** `/van-hoa/phu-tho/bao-tang-hung-vuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/bao-tang-hung-vuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__bao-tang-hung-vuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/bao-tang-hung-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/bao-tang-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/bao-tang-hung-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/bao-tang-hung-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/bao-tang-hung-vuong | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/bao-tang-hung-vuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/bao-tang-hung-vuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[7]` | có niên đại khoảng 2.500–2.300 năm cách ngày nay | date d'environ 2 500 à 2 300 ans avant notre ère | `historical_error` | 'cách ngày nay' (before present, khoảng 500–300 TCN) bị dịch sai thành 'avant notre ère' (trước Công nguyên, sai lệch 2.000 năm). | date d'environ 2 500 à 2 300 ans avant nos jours |
| `ja` | 🟠 HIGH | `description, blocks[5]` | văn hóa Phùng Nguyên, Đồng Đậu, Gò Mun và Đông Sơn | フンヴオン文化、ドンダウ文化、ゴームン文化、ドンソン文化 | `mistranslation` | Tên nền văn hóa khảo cổ 'Phùng Nguyên' bị dịch sai thành 'フンヴオン文化' (văn hóa Hùng Vương). | フングエン文化、ドンダウ文化、ゴームン文化、ドンソン文化 |
