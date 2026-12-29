# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/xa-nghia-tru`

- **Route:** `/van-hoa/hung-yen/xa-nghia-tru`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/xa-nghia-tru
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__xa-nghia-tru.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/xa-nghia-tru | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất có bề dày... Trên địa bàn hiện còn lưu giữ hệ thống đình, chùa truyền thống... | 19 blocks vs 18 blocks in vi (blocks[4] split into blocks[4] and blocks[5]) | `array_mismatch` | Mảng blocks của bản 'de' có 19 phần tử so với 18 của 'vi' vì đã tách đoạn vi.blocks[4] thành 2 phần tử riêng là blocks[4] và blocks[5]. | Gộp blocks[4] và blocks[5] thành một đoạn tương ứng với vi.blocks[4]. |
| `en` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất có bề dày... Trên địa bàn hiện còn lưu giữ hệ thống đình, chùa truyền thống... | 19 blocks vs 18 blocks in vi (blocks[4] split into blocks[4] and blocks[5]) | `array_mismatch` | Mảng blocks của bản 'en' có 19 phần tử so với 18 của 'vi' vì đã tách đoạn vi.blocks[4] (2 câu) thành 2 phần tử riêng là blocks[4] và blocks[5]. | Gộp blocks[4] và blocks[5] thành một đoạn tương ứng với vi.blocks[4]. |
| `es` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất có bề dày... Trên địa bàn hiện còn lưu giữ hệ thống đình, chùa truyền thống... | 19 blocks vs 18 blocks in vi (blocks[4] split into blocks[4] and blocks[5]) | `array_mismatch` | Mảng blocks của bản 'es' có 19 phần tử so với 18 của 'vi' vì đã tách đoạn vi.blocks[4] thành 2 phần tử riêng là blocks[4] và blocks[5]. | Gộp blocks[4] và blocks[5] thành một đoạn tương ứng với vi.blocks[4]. |
| `fr` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất có bề dày... Trên địa bàn hiện còn lưu giữ hệ thống đình, chùa truyền thống... | 19 blocks vs 18 blocks in vi (blocks[4] split into blocks[4] and blocks[5]) | `array_mismatch` | Mảng blocks của bản 'fr' có 19 phần tử so với 18 của 'vi' vì đã tách đoạn vi.blocks[4] thành 2 phần tử riêng là blocks[4] và blocks[5]. | Gộp blocks[4] và blocks[5] thành một đoạn tương ứng với vi.blocks[4]. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | được Nhà nước phong tặng danh hiệu Anh hùng Lực lượng vũ trang nhân dân | ont reçu du État le titre de Héros des Forces armées populaires | `grammar` | Sai ngữ pháp tiếng Pháp: dùng 'du État' trước danh từ bắt đầu bằng nguyên âm (phải dùng 'de l'État'). | ont reçu de l'État le titre de Héros des Forces armées populaires |
| `ja` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất... Các công trình này... Bên cạnh đó... Đồng thời... | 15 blocks vs 18 blocks in vi (vi.blocks[4..7] merged into single blocks[4]) | `array_mismatch` | Mảng blocks của bản 'ja' có 15 phần tử so với 18 của 'vi' vì đã gộp cả 4 đoạn thân bài (vi.blocks[4..7]) vào chung một phần tử blocks[4]. | Tách blocks[4] thành 4 đoạn riêng tương ứng với vi.blocks[4..7]. |
| `ko` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất... Các công trình này... Bên cạnh đó... Đồng thời... | 15 blocks vs 18 blocks in vi (vi.blocks[4..7] merged into single blocks[4]) | `array_mismatch` | Mảng blocks của bản 'ko' có 15 phần tử so với 18 của 'vi' vì đã gộp cả 4 đoạn thân bài (vi.blocks[4..7]) vào chung một phần tử blocks[4]. | Tách blocks[4] thành 4 đoạn riêng tương ứng với vi.blocks[4..7]. |
| `zh` | 🟡 MEDIUM | `blocks` | Nghĩa Trụ là vùng đất... Các công trình này... Bên cạnh đó... Đồng thời... | 15 blocks vs 18 blocks in vi (vi.blocks[4..7] merged into single blocks[4]) | `array_mismatch` | Mảng blocks của bản 'zh' có 15 phần tử so với 18 của 'vi' vì đã gộp cả 4 đoạn thân bài (vi.blocks[4..7]) vào chung một phần tử blocks[4]. | Tách blocks[4] thành 4 đoạn riêng tương ứng với vi.blocks[4..7]. |
| `ko` | 🔵 LOW | `h1` | Xã Nghĩa Trụ | 응에아쭈 사 | `proper_noun` | Phiên âm 'Nghĩa Trụ' thành '응에아쭈' chưa chuẩn âm tiếng Việt (nên là '응이아쭈'). Lỗi lặp ở title, description, headings[0], blocks[2], blocks[4]. | 응이아쭈 사 |
| `zh` | 🔵 LOW | `blocks[4]` | Nghĩa Trụ còn là vùng đất giàu truyền thống cách mạng và hiếu học | 义柱还是一片的革命传统和好学传统深厚的土地 | `grammar` | Thừa trợ từ '的' trong cụm '一片的革命传统' (viết đúng là '一片'). | 义柱还是一片革命传统和好学传统深厚的土地 |
