# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/tuong-quan-am`

- **Route:** `/van-hoa/son-la/tuong-quan-am`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/tuong-quan-am
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__tuong-quan-am.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/tuong-quan-am | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/tuong-quan-am | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/tuong-quan-am | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/tuong-quan-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/tuong-quan-am | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `headings[4], blocks[5], blocks[10], blocks[11]` | người Thái / người Thái trắng | los tailandeses / los tailandeses blancos | `cultural_term` | Dịch sai dân tộc Thái ở Việt Nam thành 'los tailandeses' (người quốc tịch Thái Lan). | el pueblo thái / los thái blancos |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[15]` | Đền Hạ | Hạ祠 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Hạ) với chữ Hán/Nhật (祠) trong mục Địa điểm gần đây. | ハー祠 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[17]` | Đền Nàng Han | Nàng Han祠 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Nàng Han) với chữ Hán/Nhật (祠) trong mục Địa điểm gần đây. | ナン・ハン祠 |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[15]` | Đền Hạ | Hạ 사당 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Hạ) với chữ Hàn (사당) trong mục Địa điểm gần đây. | 하 사당 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[17]` | Đền Nàng Han | Nàng Han 사당 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Nàng Han) với chữ Hàn (사당) trong mục Địa điểm gần đây. | 낭한 사당 |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[15]` | Đền Hạ | Hạ庙 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Hạ) với chữ Hán (庙) trong mục Địa điểm gần đây. | 下庙 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[17]` | Đền Nàng Han | Nàng Han庙 | `mixed_script` | Trộn chữ Latinh có dấu tiếng Việt (Nàng Han) với chữ Hán (庙) trong mục Địa điểm gần đây. | 南汉庙 |
