# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/den-an-bien`

- **Route:** `/van-hoa/quang-ninh/den-an-bien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/den-an-bien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__den-an-bien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/den-an-bien | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/den-an-bien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/den-an-bien | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/den-an-bien | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/den-an-bien | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[7], blocks[14]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh Pagoda | `broken_name` | Lỗi cắt chuỗi khi dịch tên địa điểm gần đây: mất chữ "Chùa", còn sót "- quán Ngọc Thanh" gắn với "Pagoda". | Ngoc Thanh Pagoda - Temple |
| `ja` | 🟠 HIGH | `headings[7], blocks[14]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `broken_name` | Lỗi cắt chuỗi và trộn tiếng Việt có dấu trong phần Địa điểm gần đây. | 寺 – 観 ゴックタイン |
| `ko` | 🟠 HIGH | `headings[7], blocks[14]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh 사찰 | `broken_name` | Lỗi cắt chuỗi và trộn tiếng Việt có dấu trong phần Địa điểm gần đây. | 응옥타인 사찰 - 도관 |
| `zh` | 🟠 HIGH | `headings[7], blocks[14]` | Chùa - quán Ngọc Thanh | - quán Ngọc Thanh寺 | `broken_name` | Lỗi cắt chuỗi và trộn tiếng Việt có dấu trong phần Địa điểm gần đây. | 玉清寺-观 |
| `ja` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Bắc Mã / Chùa Quỳnh Lâm | Bắc Mã寺 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Nhật. | バクマー寺 / クインラム寺 |
| `ko` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Bắc Mã / Chùa Quỳnh Lâm | Bắc Mã 사찰 / Quỳnh Lâm 사찰 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hangul trong bản tiếng Hàn. | 박마 사찰 / 꾸인럼 사찰 |
| `zh` | 🟡 MEDIUM | `description, headings[3], blocks[5], blocks[6]` | núi Vẻn | Vẻn山 | `leftover_vietnamese` | Để sót từ tiếng Việt có dấu "Vẻn" ghép với chữ Hán "山" trong bản tiếng Trung. | 文山 (hoặc 温山) |
| `zh` | 🟡 MEDIUM | `headings[8..9], blocks[15..16]` | Chùa Bắc Mã / Chùa Quỳnh Lâm | Bắc Mã寺 / Quỳnh Lâm寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Trung. | 北马寺 / 琼林寺 |
