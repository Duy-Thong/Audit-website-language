# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-long-an`

- **Route:** `/van-hoa/tay-ninh/chua-long-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-long-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-long-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-long-an | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-long-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[4], blocks[5], blocks[10]` | phường 1, thành phố Tân An trước đây / khu vực Tân An | 떠이닌시 1坊에 속해 있었습니다 / 떠이닌 지역에서 | `mistranslation_place_name` | Dịch nhầm địa danh 'Tân An' thành '떠이닌' (Tây Ninh) ở tiêu đề phụ và thân bài (blocks[4], [5], [10]). | Thay '떠이닌시' / '떠이닌' bằng '떤안시' / '떤안' ở các vị trí tương ứng với Tân An. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | sườn gỗ căm xe | カム xe 木材の骨組み | `mixed_script` | Trộn chữ Katakana 'カム' với chữ Latin 'xe' chưa phiên âm giữa câu tiếng Nhật. | カムセー（căm xe）木材の骨組み |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[12]` | phường Long An / phường 1 | 롱안坊 / 1坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 / 1동 (hoặc 롱안구 / 1구) |
