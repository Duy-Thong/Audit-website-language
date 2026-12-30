# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung`

- **Route:** `/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__khu-di-tich-lich-su-den-hung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/khu-di-tich-lich-su-den-hung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[5..6], blocks[12..13]` | Đền thờ Quốc Tổ Lạc Long Quân; Làng cổ Hùng Lô | thờ Quốc Tổ Lạc Long Quân Temple; cổ Hùng Lô Village | `leftover_vietnamese` | Sót động từ 'thờ' và tính từ 'cổ' tiếng Việt viết thường trong tên địa điểm tiếng Anh. | Quốc Tổ Lạc Long Quân Temple; Hùng Lô Ancient Village |
| `ja` | 🟠 HIGH | `headings[4..6], blocks[11..13]` | Bảo tàng Hùng Vương; Đền thờ Quốc Tổ Lạc Long Quân; Làng cổ Hùng Lô | Hùng Vương博物館; thờ Quốc Tổ Lạc Long Quân祠; cổ Hùng Lô村 | `leftover_vietnamese_mixed_script` | Sót từ tiếng Việt ('thờ', 'cổ') và trộn chữ Latin có dấu với chữ Hán/Nhật. | 雄王博物館; 国祖ラク・ロン・クアン祠; フンロー古村 |
| `ko` | 🟠 HIGH | `headings[4..6], blocks[11..13]` | Bảo tàng Hùng Vương; Đền thờ Quốc Tổ Lạc Long Quân; Làng cổ Hùng Lô | Hùng Vương 박물관; thờ Quốc Tổ Lạc Long Quân 사당; cổ Hùng Lô 마을 | `leftover_vietnamese_mixed_script` | Sót từ tiếng Việt ('thờ', 'cổ') và trộn chữ Latin có dấu với tiếng Hàn. | 흥왕 박물관; 국조 락롱꾸언 사당; 흥로 고대 마을 |
| `zh` | 🟠 HIGH | `headings[4..6], blocks[11..13]` | Bảo tàng Hùng Vương; Đền thờ Quốc Tổ Lạc Long Quân; Làng cổ Hùng Lô | Hùng Vương博物馆; thờ Quốc Tổ Lạc Long Quân庙; cổ Hùng Lô村 | `leftover_vietnamese_mixed_script` | Sót từ tiếng Việt ('thờ', 'cổ') và trộn chữ Latin có dấu với chữ Hán. | 雄王博物馆; 国祖雒龙君庙; 雄炉古村 |
| `de` | 🔵 LOW | `blocks[5]` | Đền Quốc Tổ Lạc Long Quân | den Tempel der Nationalahnen Lạc Long Quân | `grammar_number` | Lạc Long Quân là một nhân vật (số ít), nhưng dịch số nhiều 'der Nationalahnen'. | den Tempel des Nationalahns Lạc Long Quân |
| `fr` | 🔵 LOW | `blocks[5]` | Đền Quốc Tổ Lạc Long Quân | le temple des Ancêtres Nationaux Lạc Long Quân | `grammar_number` | Lạc Long Quân là một nhân vật (Quốc Tổ số ít), nhưng lại dịch số nhiều 'des Ancêtres Nationaux'. | le temple de l'Ancêtre National Lạc Long Quân |
