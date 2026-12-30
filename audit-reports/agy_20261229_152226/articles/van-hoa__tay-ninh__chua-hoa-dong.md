# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-hoa-dong`

- **Route:** `/van-hoa/tay-ninh/chua-hoa-dong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-hoa-dong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-hoa-dong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-hoa-dong | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-hoa-dong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-hoa-dong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[4], blocks[10], blocks[11], blocks[13]` | Ba gian, ba nhịp | 三間、三柱 / 三間三柱 | `wrong_cultural_term` | Dịch 'ba nhịp' (ba bước gian/nhịp kiến trúc) thành '三柱' (ba cột), mâu thuẫn với '四柱式' (tứ trụ) ở cùng đoạn. | 三間・三スパン（または三間三架） |
| `ja` | 🔵 LOW | `description` | Núi Bà Đen (ngầm định trong mô tả) | バデ山へ巡礼する仏教徒 | `wrong_place_name` | Lỗi chính tả phiên âm tên núi Bà Đen thành 'バデ山' (thiếu âm 'ン'). | バデン山へ巡礼する仏教徒 |
| `ko` | 🔵 LOW | `description` | Núi Bà Đen (ngầm định trong mô tả) | 바데산으로 순례를 떠나는 | `wrong_place_name` | Lỗi chính tả phiên âm tên núi Bà Đen thành '바데산' (thiếu âm 'ㄴ'). | 바덴산으로 순례를 떠나는 |
