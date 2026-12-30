# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken`

- **Route:** `/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-thien-lam-chua-go-ken.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-thien-lam-chua-go-ken | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[7]` | Xung quanh chùa khi ấy có nhiều bụi dây kén mọc dày | Rund um die Pagode wuchsen damals viele dichte Kokosranken | `mistranslation` | Dịch sai 'dây kén' (loài cây dây leo, gắn với chữ kén/tơ tằm) thành 'Kokosranken' (dây dừa). | Sửa 'Kokosranken' thành 'Kokonranken' hoặc 'Schlingpflanzen (Dây kén)'. |
| `zh` | 🟠 HIGH | `title, h1, headings, blocks` | Chùa Thiền Lâm (Chùa Gò Kén) | 禅林寺（高棉丘寺） | `mistranslation_proper_name` | Dịch sai tên 'Gò Kén' (gò đất nhiều dây kén) thành '高棉丘寺' (chùa gò Cao Miên/Khmer). | Sửa thành '鹅茧寺' hoặc '茧丘寺' theo đúng nghĩa 'Gò Kén' trong bài. |
| `en` | 🟡 MEDIUM | `headings, blocks` | Chùa Quan Âm \| Quan Âm Tự (15 headings, 22 blocks) | Quan Am Pagoda (14 headings, 21 blocks) | `array_length_mismatch` | Thiếu 1 phần tử ở mục Địa điểm gần đây: 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục 'Quan Am Pagoda'. | Giữ đủ 15 headings và 22 blocks, phân biệt 'Quan Am Pagoda' và 'Quan Am Tu Pagoda'. |
| `ja` | 🟡 MEDIUM | `headings, blocks` | Chùa Quan Âm \| Quan Âm Tự (15 headings, 22 blocks) | 観音寺 (14 headings, 21 blocks) | `array_length_mismatch` | Thiếu 1 phần tử ở mục Địa điểm gần đây: 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục '観音寺'. | Giữ đủ 15 headings và 22 blocks, phân biệt hai địa điểm. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Hòa Đồng | Hòa Đồng寺 | `mixed_script_untranslated` | Tên địa điểm trộn chữ Latin có dấu tiếng Việt 'Hòa Đồng' với chữ Hán Nhật '寺'. | Dịch hoặc phiên âm katakana đồng nhất, ví dụ: ホアドン寺. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Hòa Đồng | Hòa Đồng 사찰 | `mixed_script_untranslated` | Tên địa điểm trộn chữ Latin có dấu tiếng Việt 'Hòa Đồng' với tiếng Hàn '사찰'. | Phiên âm tiếng Hàn đồng nhất: 호아동 사찰. |
| `zh` | 🟡 MEDIUM | `headings, blocks` | Chùa Quan Âm \| Quan Âm Tự (15 headings, 22 blocks) | 观音寺 (14 headings, 21 blocks) | `array_length_mismatch` | Thiếu 1 phần tử ở mục Địa điểm gần đây: 'Chùa Quan Âm' và 'Quan Âm Tự' bị gộp thành 1 mục '观音寺'. | Giữ đủ 15 headings và 22 blocks, phân biệt hai địa điểm. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Chùa Hòa Đồng | Hòa Đồng寺 | `mixed_script_untranslated` | Tên địa điểm trộn chữ Latin có dấu tiếng Việt 'Hòa Đồng' với chữ Hán '寺'. | Dịch sang tiếng Trung đồng nhất: 和同寺. |
