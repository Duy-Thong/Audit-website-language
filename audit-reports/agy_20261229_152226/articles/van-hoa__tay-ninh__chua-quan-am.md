# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-quan-am`

- **Route:** `/van-hoa/tay-ninh/chua-quan-am`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-quan-am
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-quan-am.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-quan-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-quan-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-quan-am | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-quan-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-quan-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-quan-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-quan-am | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings, blocks` | headings[6]: Quan Âm Tự (vi không có heading 'Gần tám thập kỷ...') | headings[3] thừa 'Nearly eight decades...'; thiếu 'Quan Âm Tự' (blocks 21 vs 22) | `array_mismatch` | Mảng headings có cùng độ dài 14 nhưng thừa mục 'Nearly eight decades...' và thiếu 'Quan Âm Tự'; blocks thiếu 'Quan Âm Tự' (21 vs 22). | Đồng bộ heading và bổ sung 'Quan Am Pagoda' / 'Quan Am Tu' vào NEARBY PLACES. |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[10]` | phường Long An | 롱안坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 (hoặc 롱안구) |
| `ko` | 🟡 MEDIUM | `blocks[7]` | từng liệt kê Chùa Quan Âm trong số các tự viện... | 기록한 사찰 중 하나로 listed되어 있습니다. | `mixed_script` | Sót từ tiếng Anh 'listed' viết liền với đuôi tiếng Hàn '되어 있습니다'. | 기록한 사찰 중 하나로 등재되어 있습니다. |
| `de` | 🔵 LOW | `blocks` | blocks[4] là heading bài viết | blocks[4] thêm thông báo chưa có bản dịch hoàn chỉnh (blocks 23 vs 22) | `array_mismatch` | Lệch độ dài mảng blocks (23 vs 22) do bản de chèn thêm 1 block thông báo chưa dịch. | Hoàn tất bản dịch tiếng Đức và bỏ block thông báo fallback. |
| `es` | 🔵 LOW | `blocks` | blocks[4] là heading bài viết | blocks[4] thêm thông báo chưa có bản dịch hoàn chỉnh (blocks 23 vs 22) | `array_mismatch` | Lệch độ dài mảng blocks (23 vs 22) do bản es chèn thêm 1 block thông báo chưa dịch. | Hoàn tất bản dịch tiếng Tây Ban Nha và bỏ block thông báo fallback. |
| `fr` | 🔵 LOW | `blocks` | blocks[4] là heading bài viết | blocks[4] thêm thông báo chưa có bản dịch hoàn chỉnh (blocks 23 vs 22) | `array_mismatch` | Lệch độ dài mảng blocks (23 vs 22) do bản fr chèn thêm 1 block thông báo chưa dịch. | Hoàn tất bản dịch tiếng Pháp và bỏ block thông báo fallback. |
| `ja` | 🔵 LOW | `headings` | headings không có 'Gần tám thập kỷ duy trì đời sống tu học' | headings[3]: 約80年にわたる修行生活の維持 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ja đưa thêm tiểu mục '約80年にわたる修行生活の維持' vào headings. | Đồng bộ danh sách headings giữa bản vi và ja. |
| `ko` | 🔵 LOW | `headings` | headings không có 'Gần tám thập kỷ duy trì đời sống tu học' | headings[3]: 팔십 년 가까이 수행 생활을 이어오다 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản ko đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và ko. |
| `zh` | 🔵 LOW | `headings` | headings không có 'Gần tám thập kỷ duy trì đời sống tu học' | headings[3]: 近八十年维持修学生活 (headings 15 vs 14) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 14) do bản zh đưa thêm tiểu mục vào headings. | Đồng bộ danh sách headings giữa bản vi và zh. |
