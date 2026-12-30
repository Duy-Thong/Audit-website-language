# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-thien-khanh`

- **Route:** `/van-hoa/tay-ninh/chua-thien-khanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-thien-khanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-thien-khanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-thien-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-thien-khanh | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-thien-khanh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 3 | 0 | 0 | 3 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-thien-khanh | 🔵 LOW | 2 | 0 | 0 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[14..15]` | Chùa Thiên Châu / Chùa Bình An | Thiên Châu寺 / Bình An寺 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' trong phần địa điểm gần đây. | ティエンチャウ寺 / ビンアン寺 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Long An | 롱안坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 (hoặc 롱안구) |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[14..15]` | Chùa Thiên Châu / Chùa Bình An | Thiên Châu 사찰 / Bình An 사찰 | `mixed_script` | Sót tiếng Việt có dấu ghép với '사찰' trong phần địa điểm gần đây. | 티엔쩌우 사찰 / 빈안 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[14..16]` | Chùa Thiên Châu / Chùa Bình An / Khu Di tích Chiến thắng Ấp Bắc | Thiên Châu寺 / Bình An寺 / Ấp Bắc胜利遗址区 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán trong phần địa điểm gần đây. | 天珠寺 / 平安寺 / 邑北胜利遗址区 |
| `de` | 🔵 LOW | `blocks[11]` | trên đài sen | auf einem Lotsthron | `typo` | Lỗi chính tả tiếng Đức 'Lotsthron' thiếu chữ 'u' hoặc 'o' (đúng là 'Lotusthron' hoặc 'Lotosthron'). | auf einem Lotusthron |
| `de` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: Ein Erscheinungsbild, das durch zahlreiche Restaurierungen... (15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản de đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và de. |
| `de` | 🔵 LOW | `headings[7..8], blocks[14..15]` | Chùa Thiên Châu / Chùa Bình An | Chùa Thiên Châu / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Thiên Châu / Pagode Bình An |
| `en` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: An appearance built up through many renovations (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản en đưa thêm tiểu mục 'An appearance built up...' vào headings. | Đồng bộ danh sách headings giữa bản vi và en. |
| `es` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: Una apariencia enriquecida a través de varias restauraciones (15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản es đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và es. |
| `es` | 🔵 LOW | `headings[7..8], blocks[14..15]` | Chùa Thiên Châu / Chùa Bình An | Chùa Thiên Châu / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagoda'. | Pagoda Thiên Châu / Pagoda Bình An |
| `fr` | 🔵 LOW | `headings[6..7], blocks[14..15]` | Chùa Thiên Châu / Chùa Bình An | Chùa Thiên Châu / Chùa Bình An | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Thiên Châu / Pagode Bình An |
| `ja` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 度重なる改修によって培われた姿 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ja đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và ja. |
| `ko` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 여러 차례 중수를 거쳐 다듬어진 모습 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ko đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và ko. |
| `zh` | 🔵 LOW | `headings` | headings không có 'Diện mạo được bồi đắp qua nhiều lần trùng tu' | headings[4]: 历经多次重修的面貌 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản zh đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và zh. |
