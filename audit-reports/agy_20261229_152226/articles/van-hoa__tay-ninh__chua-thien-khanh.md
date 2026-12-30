# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-thien-khanh`

- **Route:** `/van-hoa/tay-ninh/chua-thien-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-thien-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-thien-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-thien-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-khanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Long An | 롱안坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 (hoặc 롱안구) |
| `de` | 🔵 LOW | `blocks[11]` | trên đài sen | auf einem Lotsthron | `typo` | Lỗi chính tả tiếng Đức 'Lotsthron' thiếu chữ 'u' hoặc 'o' (đúng là 'Lotusthron' hoặc 'Lotosthron'). | auf einem Lotusthron |
| `de` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: Ein Erscheinungsbild, das durch zahlreiche Restaurierungen... (15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản de đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và de. |
| `en` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: An appearance built up through many renovations (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản en đưa thêm tiểu mục 'An appearance built up...' vào headings. | Đồng bộ danh sách headings giữa bản vi và en. |
| `es` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: Una apariencia enriquecida a través de varias restauraciones (15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản es đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và es. |
| `ja` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 度重なる改修によって培われた姿 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ja đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và ja. |
| `ko` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 여러 차례 중수를 거쳐 다듬어진 모습 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ko đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và ko. |
| `zh` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 历经多次重修的面貌 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản zh đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và zh. |
