# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/lang-co-hung-lo`

- **Route:** `/van-hoa/phu-tho/lang-co-hung-lo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/lang-co-hung-lo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__lang-co-hung-lo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/lang-co-hung-lo | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/lang-co-hung-lo | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/lang-co-hung-lo | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/lang-co-hung-lo | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/lang-co-hung-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/lang-co-hung-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/lang-co-hung-lo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[5], blocks[11]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân Temple | `leftover_vietnamese` | Sót động từ 'thờ' tiếng Việt viết thường trong tên địa điểm tiếng Anh. | Quốc Tổ Lạc Long Quân Temple |
| `ja` | 🟠 HIGH | `headings[4..5], blocks[10..11]` | Tháp Bình Sơn; Đền thờ Quốc Tổ Lạc Long Quân | Bình Sơn塔; thờ Quốc Tổ Lạc Long Quân祠 | `leftover_vietnamese_mixed_script` | Sót từ 'thờ' tiếng Việt và trộn chữ Latin có dấu với chữ Hán/Nhật. | ビンソン塔; 国祖ラク・ロン・クアン祠 |
| `ko` | 🟠 HIGH | `headings[4..5], blocks[10..11]` | Tháp Bình Sơn; Đền thờ Quốc Tổ Lạc Long Quân | Bình Sơn 탑; thờ Quốc Tổ Lạc Long Quân 사당 | `leftover_vietnamese_mixed_script` | Sót từ 'thờ' tiếng Việt và trộn chữ Latin có dấu với tiếng Hàn. | 빈선 탑; 국조 락롱꾸언 사당 |
| `zh` | 🟠 HIGH | `headings[4..5], blocks[10..11]` | Tháp Bình Sơn; Đền thờ Quốc Tổ Lạc Long Quân | Bình Sơn塔; thờ Quốc Tổ Lạc Long Quân庙 | `leftover_vietnamese_mixed_script` | Sót từ 'thờ' tiếng Việt và trộn chữ Latin có dấu với chữ Hán. | 平山塔; 国祖雒龙君庙 |
| `ja` | 🟡 MEDIUM | `blocks[5]` | đình được xây dựng năm 1647, dưới thời Lê Trung Hưng | 亭は黎中兴期の1647年に建立され | `mixed_script` | Dùng chữ Hán giản thể Trung Quốc '兴' trong văn bản tiếng Nhật thay vì chữ Nhật '興'. | 亭は黎中興期の1647年に建立され |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | phường Vân Phú | 번푸坊 | `mixed_script` | Lẫn chữ Hán '坊' trực tiếp vào câu tiếng Hàn (không phải chú thích trong ngoặc đơn). | 번푸동 |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[16]` | Đình Thổ Tang | 土江亭 | `wrong_place_name` | Dịch sai địa danh 'Thổ Tang' thành '土江' (Thổ Giang). | 土唐亭 |
