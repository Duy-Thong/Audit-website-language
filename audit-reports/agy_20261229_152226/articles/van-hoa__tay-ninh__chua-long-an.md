# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-long-an`

- **Route:** `/van-hoa/tay-ninh/chua-long-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-long-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-long-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-long-an | 🟠 HIGH | 4 | 1 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-long-an | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[4], blocks[5], blocks[10]` | phường 1, thành phố Tân An trước đây / khu vực Tân An | 떠이닌시 1坊에 속해 있었습니다 / 떠이닌 지역에서 | `mistranslation_place_name` | Dịch nhầm địa danh 'Tân An' thành '떠이닌' (Tây Ninh) ở tiêu đề phụ và thân bài (blocks[4], [5], [10]). | Thay '떠이닌시' / '떠이닌' bằng '떤안시' / '떤안' ở các vị trí tương ứng với Tân An. |
| `de` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | ORTE IN DER NÄHE (8 mục, thêm 5 địa điểm: Pagode Pháp Bảo...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần ORTE IN DER NÄHE có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và de. |
| `en` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục: Chùa Hiệp Long, Chùa Bảo Pháp, Địa đạo An Thới) | NEARBY PLACES (8 mục, thêm 5 địa điểm: Pháp Bảo Pagoda, Cam Phong Pagoda...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần NEARBY PLACES có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và en (3 hoặc 8 mục). |
| `es` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | LUGARES CERCANOS (8 mục, thêm 5 địa điểm: Pagoda Pháp Bảo...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần LUGARES CERCANOS có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và es. |
| `fr` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | LIEUX À PROXIMITÉ (8 mục, thêm 5 địa điểm: Pagode Pháp Bảo...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần LIEUX À PROXIMITÉ có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và fr. |
| `ja` | 🟡 MEDIUM | `blocks[7]` | sườn gỗ căm xe | カム xe 木材の骨組み | `mixed_script` | Trộn chữ Katakana 'カム' với chữ Latin 'xe' chưa phiên âm giữa câu tiếng Nhật. | カムセー（căm xe）木材の骨組み |
| `ja` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | 周辺のスポット (8 mục, thêm 5 địa điểm: ファップバオ寺, カムフォン寺...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần 周辺のスポット có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và ja. |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Hiệp Long寺 / Bảo Pháp寺 / Địa đạo An Thới | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' và giữ nguyên 'Địa đạo An Thới' trong bản tiếng Nhật. | ヒエップロン寺 / バオファップ寺 / アントイ地下道 |
| `ko` | 🟡 MEDIUM | `blocks[5], blocks[12]` | phường Long An / phường 1 | 롱안坊 / 1坊 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn. | 롱안동 / 1동 (hoặc 롱안구 / 1구) |
| `ko` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | 주변 장소 (8 mục, thêm 5 địa điểm: 파프바오 사원, 껌퐁 사원...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần 주변 장소 có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và ko. |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Hiệp Long 사찰 / Bảo Pháp 사찰 / Địa đạo An Thới | `mixed_script` | Sót tiếng Việt có dấu ghép với '사찰' và giữ nguyên 'Địa đạo An Thới' trong bản tiếng Hàn. | 히엡롱 사찰 / 바오팝 사찰 / 안터이 땅굴 |
| `zh` | 🟡 MEDIUM | `headings, blocks` | ĐỊA ĐIỂM GẦN ĐÂY (3 mục) | 附近地点 (8 mục, thêm 5 địa điểm: 法宝寺, 锦峰寺...) | `array_mismatch` | Lệch độ dài mảng headings (15 vs 10) và blocks (23 vs 18) do phần 附近地点 có thêm 5 địa điểm không có trong bản vi. | Đồng bộ danh sách Địa điểm gần đây giữa bản vi và zh. |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Hiệp Long寺 / Bảo Pháp寺 / Địa đạo An Thới | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' và giữ nguyên 'Địa đạo An Thới' trong bản tiếng Trung. | 协隆寺 / 宝法寺 / 安泰地道 |
| `de` | 🔵 LOW | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | `untranslated_term` | Giữ nguyên 'Chùa' và 'Địa đạo' tiếng Việt trong khi các địa điểm khác dùng 'Pagode'. | Pagode Hiệp Long / Pagode Bảo Pháp / Tunnel von An Thới |
| `en` | 🔵 LOW | `headings[9], blocks[17]` | Địa đạo An Thới | Địa đạo An Thới | `untranslated_term` | Sót danh từ chung tiếng Việt 'Địa đạo' chưa được dịch sang tiếng Anh trong mục địa điểm gần đây. | An Thoi Tunnels |
| `es` | 🔵 LOW | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | `untranslated_term` | Giữ nguyên 'Chùa' và 'Địa đạo' tiếng Việt trong khi các địa điểm khác dùng 'Pagoda'. | Pagoda Hiệp Long / Pagoda Bảo Pháp / Túneles de An Thới |
| `fr` | 🔵 LOW | `headings[7..9], blocks[15..17]` | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | Chùa Hiệp Long / Chùa Bảo Pháp / Địa đạo An Thới | `untranslated_term` | Giữ nguyên 'Chùa' và 'Địa đạo' tiếng Việt trong khi các địa điểm khác dùng 'Pagode'. | Pagode Hiệp Long / Pagode Bảo Pháp / Tunnels d'An Thới |
