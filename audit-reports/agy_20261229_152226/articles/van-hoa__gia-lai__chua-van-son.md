# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-van-son`

- **Route:** `/van-hoa/gia-lai/chua-van-son`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-van-son
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-van-son.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-van-son | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-van-son | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | (gộp blocks[6] và blocks[7] thành 1 block) | `index_shift` | Bản ja chỉ có 22 blocks (so với 23 ở vi) do gộp heading blocks[6] và đoạn văn blocks[7], gây lệch index toàn bộ phần sau. **→ Gợi ý:** Tách lại blocks[6] (heading) và blocks[7] (paragraph) khớp với cấu trúc mảng của vi. |
| `ko` | 🟠 HIGH | `blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | (gộp blocks[6] và blocks[7] thành 1 block) | `index_shift` | Bản ko chỉ có 22 blocks (so với 23 ở vi) do gộp heading blocks[6] và đoạn văn blocks[7], gây lệch index toàn bộ phần sau. **→ Gợi ý:** Tách lại blocks[6] (heading) và blocks[7] (paragraph) khớp với cấu trúc mảng của vi. |
| `zh` | 🟠 HIGH | `blocks[6]` | Dấu mốc đổi tên và xây dựng đời sống Phật giáo | (gộp blocks[6] và blocks[7] thành 1 block) | `index_shift` | Bản zh chỉ có 22 blocks (so với 23 ở vi) do gộp heading blocks[6] và đoạn văn blocks[7], gây lệch index toàn bộ phần sau. **→ Gợi ý:** Tách lại blocks[6] (heading) và blocks[7] (paragraph) khớp với cấu trúc mảng của vi. |
