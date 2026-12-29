# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do`

- **Route:** `/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/com-me-tri-sac-xanh-thanh-tao-giua-long-thu-do | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 5/4 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 5/4 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 5/4 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 5/4 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks/headings` | blocks/headings | blocks 25/24, headings 5/4 | `unreported_len_mismatch` | Lệch số lượng phần tử mảng: blocks 25/24, headings 5/4 | Kiểm tra và đồng bộ số phần tử mảng blocks/headings với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `title` | Cốm Mễ Trì - Sắc xanh thanh tao giữa lòng thủ đô - Hà Nội \| Deep Culture | 麊池绿米糕——首都中心的清雅翠色 - 河内 \| Deep Culture | `wrong_cultural_term` | Dịch sai 'Mễ Trì' thành '麊池' và 'Cốm' thành '绿米糕' (bánh cốm). | 米池扁米——首都中心的清雅翠色 - 河内 \| Deep Culture |
| `en` | 🟡 MEDIUM | `headings` | Mảng headings có 4 phần tử | Mảng headings có 5 phần tử (dư 1 heading tiêu đề) | `array_index_shift` | Lệch độ dài mảng headings (5 vs 4) làm lệch index các mục. | Đồng bộ mảng headings với bản vi (4 phần tử). |
