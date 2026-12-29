# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-hang-pho`

- **Route:** `/van-hoa/lao-cai/den-hang-pho`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-hang-pho
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-hang-pho.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-hang-pho | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-hang-pho | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-hang-pho | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-hang-pho | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-hang-pho | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-hang-pho | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-hang-pho | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[12]` | đền Hàng Phố là điểm dừng chân thuận tiện để tìm hiểu lịch sử | 하방포 사당은 사파의 역사...알아보기에 편리한 들러리 장소이며 | `MISTRANSLATION` | Dịch sai 'điểm dừng chân' thành '들러리 장소' ('들러리' nghĩa là người làm nền/phù dâu/phù rể), sai hoàn toàn ngữ nghĩa. | 항포 사당은 ... 알아보기에 편리하게 들를 수 있는 곳이며 |
| `ko` | 🟠 HIGH | `title` | Đền Hàng Phố - Lào Cai \| Deep Culture | 하방포 사당 - 라오까이 \| Deep Culture | `WRONG_NAME` | Tên địa danh 'Hàng Phố' bị phiên âm sai thành '하방포' (Habangpo) xuyên suốt toàn bộ bài (description, h1, headings, blocks). | 항포 사당 - 라오까이 \| Deep Culture |
| `ja` | 🔵 LOW | `headings[8]` | Đền Mẫu Sơn | Mẫu Sơn祠 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật ('Mẫu Sơn祠', lặp lại ở blocks[15]). | 母山祠 |
| `zh` | 🔵 LOW | `headings[8]` | Đền Mẫu Sơn | Mẫu Sơn庙 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ('Mẫu Sơn庙', lặp lại ở blocks[15]). | 母山庙 |
