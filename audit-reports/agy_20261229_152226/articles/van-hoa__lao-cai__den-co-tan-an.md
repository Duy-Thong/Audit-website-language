# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-co-tan-an`

- **Route:** `/van-hoa/lao-cai/den-co-tan-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-co-tan-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-co-tan-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-co-tan-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-co-tan-an | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-co-tan-an | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-co-tan-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-co-tan-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-co-tan-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-co-tan-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[11]` | câu chuyện về người con gái của Hoàng Bảy | ホアン・バーの娘に関する物語 | `WRONG_NAME` | Tên nhân vật 'Hoàng Bảy' tiếp tục bị phiên âm sai thành 'ホアン・バー'. | ホアン・バイの娘に関する物語 |
| `ja` | 🟠 HIGH | `blocks[7]` | con gái của Thần vệ quốc Hoàng Bảy | 護国神ホアン・バーの娘 | `WRONG_NAME` | Tên nhân vật 'Hoàng Bảy' bị phiên âm sai thành 'ホアン・バー' (âm giống 'Hoàng Ba'), dễ gây nhầm lẫn nhân vật. | 護国神ホアン・バイの娘 |
| `ko` | 🟠 HIGH | `blocks[7]` | khu vực Quy Hóa, Châu Thủy Vỹ và Châu Văn Bàn | 꾸이호아, 쭈어투이비, 쭈어번반 지역 | `WRONG_TERM` | Từ 'Châu' (đơn vị hành chính) bị phiên âm nhầm thành '쭈어' (chùa), làm sai lệch địa danh lịch sử. | 꾸이호아, 쩌우 투이비, 쩌우 번반 지역 |
| `ja` | 🔵 LOW | `headings[7]` | Đền Bảo Hà | Bảo Hà祠 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật ('Bảo Hà祠', tương tự ở headings[8..9] và blocks[14..16]). | バオハー祠 |
| `zh` | 🔵 LOW | `headings[7]` | Đền Bảo Hà | Bảo Hà庙 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ('Bảo Hà庙', tương tự ở headings[8..9] và blocks[14..16]). | 保河庙 |
