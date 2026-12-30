# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu`

- **Route:** `/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thai-nguyen__di-tich-nha-tu-cho-chu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thai-nguyen/di-tich-nha-tu-cho-chu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2] + 5 địa điểm), blocks (33 mục: thừa 5 địa điểm) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "同時に区域内の森林..." và cả headings lẫn blocks đều thừa 5 địa điểm ở cuối. | Xóa đoạn thân bài bị lọt vào headings[2] và đồng bộ danh sách địa điểm gần đây về 3 mục như bản vi. |
| `zh` | 🟠 HIGH | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (13 mục: thừa đoạn thân bài ở headings[2] + 5 địa điểm), blocks (33 mục: thừa 5 địa điểm) | `array_length_mismatch` | headings[2] bị dính nhầm đoạn thân bài "原始空间结构和残留地基..." và cả headings lẫn blocks đều thừa 5 địa điểm ở cuối. | Xóa đoạn thân bài bị lọt vào headings[2] và đồng bộ danh sách địa điểm gần đây về 3 mục như bản vi. |
| `de` | 🟡 MEDIUM | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (12 mục), blocks (33 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây cho khớp 3 mục của bản vi. |
| `es` | 🟡 MEDIUM | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (12 mục), blocks (33 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây cho khớp 3 mục của bản vi. |
| `fr` | 🟡 MEDIUM | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (12 mục), blocks (33 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây cho khớp 3 mục của bản vi. |
| `ja` | 🟡 MEDIUM | `blocks[9]` | Song Hào được tổ chức chỉ định làm Bí thư Chi bộ Nhà tù Chợ Chu | ソン・ハオが組織からチョチュー刑務所党支部书记に任命された | `mixed_script_character` | Dùng chữ Hán giản thể tiếng Trung "书记" thay vì chữ Nhật "書記". | Sửa "党支部书记" thành "党支部書記". |
| `ko` | 🟡 MEDIUM | `headings, blocks` | headings (7 mục), blocks (28 mục) | headings (12 mục), blocks (33 mục, thừa 5 địa điểm gần đây ở cuối) | `array_length_mismatch` | Thừa 5 địa điểm gần đây ở cuối (던 두옴 사당, ATK 딘호아 박물관, 나 파우, 27-7, 보더우) so với bản vi. | Đồng bộ lại danh sách địa điểm gần đây cho khớp 3 mục của bản vi. |
| `zh` | 🟡 MEDIUM | `blocks[4]` | hiện nằm tại xóm Vườn Rau, xã Định Hóa, tỉnh Thái Nguyên | 现位于太原省定化县菜园村 | `mistranslation` | Dịch "xã Định Hóa" (đơn vị hành chính mới cấp xã) thành "定化县" (huyện Định Hóa). | Sửa "定化县" thành "定化乡". |
