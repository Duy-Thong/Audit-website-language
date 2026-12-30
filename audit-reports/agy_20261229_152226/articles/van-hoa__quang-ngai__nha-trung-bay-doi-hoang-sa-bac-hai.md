# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai`

- **Route:** `/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__nha-trung-bay-doi-hoang-sa-bac-hai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟠 HIGH | 3 | 2 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/nha-trung-bay-doi-hoang-sa-bac-hai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[10], blocks[17]` | Điện Thờ Phật Mẫu Lý Sơn | 리선 리선 불모전 | `duplication` | Lặp từ '리선' (Lý Sơn) hai lần liên tiếp trong mục Địa điểm gần đây. | Sửa thành '리선 불모전'. |
| `ko` | 🟠 HIGH | `title, h1, headings[0], headings[2], blocks[2], blocks[4..5]` | Nhà trưng bày Đội Hoàng Sa Bắc Hải | 박사 북해 황사대 전시관 | `mistranslation` | Tiêu đề và tên công trình xuyên suốt bài bị dịch sai/thêm từ '박사' (tiến sĩ). | Sửa thành '호앙사-박하이 해대 전시관'. |
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[14..15]` | Chùa Hải Lâm / Chùa Vĩnh Ân | Hải Lâm寺 / Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật '寺' ở mục Địa điểm gần đây. | Chuyển sang katakana: 'ハイラム寺', 'ヴィンアン寺'. |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[14..15]` | Chùa Hải Lâm / Chùa Vĩnh Ân | Hải Lâm 사찰 / Vĩnh Ân 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với tiếng Hàn '사찰' ở mục Địa điểm gần đây. | Chuyển thành '하이럼 사원', '빈안 사원'. |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[18]` | Thánh thất Lý Sơn | 理山圣室 | `wrong_place_name` | Tên đảo 'Lý Sơn' bị dịch sai chữ Hán thành '理山' thay vì '李山' như toàn bộ phần còn lại của bài. | Sửa thành '李山圣室'. |
| `zh` | 🟡 MEDIUM | `headings[7..8], blocks[14..15]` | Chùa Hải Lâm / Chùa Vĩnh Ân | Hải Lâm寺 / Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' ở mục Địa điểm gần đây. | Dịch sang chữ Hán: '海林寺', '永安寺'. |
| `en` | 🔵 LOW | `blocks[9]` | vị cai đội đặt tay lên cột mốc | with the cai doi placing his hand on a milestone | `untranslated_term` | Danh từ chức vụ 'cai đội' bị để nguyên tiếng Việt không dấu giữa câu tiếng Anh. | Dịch thành 'flotilla commander' hoặc 'captain (cai đội)'. |
