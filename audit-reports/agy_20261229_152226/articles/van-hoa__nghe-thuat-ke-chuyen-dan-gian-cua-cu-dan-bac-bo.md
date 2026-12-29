# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo`

- **Route:** `/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-thuat-ke-chuyen-dan-gian-cua-cu-dan-bac-bo | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to 'Der Ursprung des Chèo und die Aufführungsnächte...') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to 'The origins of chèo and nights of performance...') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to 'Origen del chèo y las noches de representación...') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to 'Origines du chèo et les soirées de représentation...') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to 'チェオの起源と庭の舞台での夜') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to '체오의 기원과 딘 마당의 공연 밤') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `zh` | 🟠 HIGH | `blocks` | Chèo là loại hình sân khấu truyền thống của người Việt, phát triển mạnh ở đồng bằng Bắc Bộ... | (Missing blocks[4]; blocks[4] jumps directly to '嘲剧的起源与亭院演出之夜') | `omission_array_mismatch` | blocks has 25 items instead of 26: the lead paragraph (vi.blocks[4]) is completely omitted. | Restore the translated lead paragraph at blocks[4]. |
| `es` | 🔵 LOW | `title` | Toàn quốc | Todo el pais | `spelling_typo` | Missing accent mark on 'país' (written as 'pais'). | Change 'Todo el pais' to 'Todo el país'. |
