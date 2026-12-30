# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-hai-lam`

- **Route:** `/van-hoa/quang-ngai/chua-hai-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-hai-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-hai-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-hai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-hai-lam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-hai-lam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-hai-lam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-hai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-hai-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-hai-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `description` | Chùa Hải Lâm là ngôi cổ tự gần 100 năm tuổi tại xã An Hải | ハイラム寺は、リソン島アンハイ社にある樹齢約100年の古刹で | `mistranslation` | Dùng sai từ '樹齢' (tuổi thọ của cây) để chỉ tuổi đời ngôi chùa. | ハイラム寺は、リソン島アンハイ社にある創建約100年の古刹で |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Kanji '寺' ở phần Địa điểm gần đây. | ヴィンアン寺 |
| `ko` | 🟡 MEDIUM | `headings[11], blocks[16]` | Điện Thờ Phật Mẫu Lý Sơn | 리선 리선 불모전 | `duplication` | Lặp từ '리선' (Lý Sơn) hai lần liên tiếp. | 리선 불모전 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Vĩnh Ân | Vĩnh Ân 사찰 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với Hangul '사찰' ở phần Địa điểm gần đây. | 빈언 사찰 |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[15]` | Thánh thất Lý Sơn | 理山圣室 | `wrong_place_name` | Dùng sai chữ Hán '理山' (Lý Sơn) thay vì '李山' như các chỗ khác trong bài. | 李山圣室 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[13]` | Chùa Vĩnh Ân | Vĩnh Ân寺 | `mixed_script` | Trộn chữ Latin tiếng Việt có dấu với chữ Hán '寺' ở phần Địa điểm gần đây. | 永恩寺 |
