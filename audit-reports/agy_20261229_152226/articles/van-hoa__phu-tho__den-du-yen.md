# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/phu-tho/den-du-yen`

- **Route:** `/van-hoa/phu-tho/den-du-yen`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/phu-tho/den-du-yen
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__phu-tho__den-du-yen.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/phu-tho/den-du-yen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/phu-tho/den-du-yen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/phu-tho/den-du-yen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/phu-tho/den-du-yen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/phu-tho/den-du-yen | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/phu-tho/den-du-yen | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/phu-tho/den-du-yen | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[4]` | tòa tiền tế 5 gian và hậu cung 3 gian | einer fünfjährigen Vorhalle und einem dreijährigen Hinterheiligtum | `mistranslation` | '5 gian' và '3 gian' (đơn vị kiến trúc) bị dịch sai nghiêm trọng thành 'fünfjährigen' (5 năm tuổi) và 'dreijährigen' (3 năm tuổi). | einer fünfjochigen Vorhalle und einem dreijochigen Hinterheiligtum |
| `de` | 🟡 MEDIUM | `blocks[7]` | kiệu bát cống | achteckige Sänften | `mistranslation` | 'kiệu bát cống' (kiệu 8 người khiêng) bị dịch nhầm thành 'achteckige Sänften' (kiệu bát giác). | achtträgrige Sänften |
| `en` | 🟡 MEDIUM | `headings[6], blocks[15]` | Đền thờ Quốc Tổ Lạc Long Quân | thờ Quốc Tổ Lạc Long Quân Temple | `untranslated_fragment` | Sót động từ tiếng Việt 'thờ' ở đầu tên địa điểm tiếng Anh. | Lạc Long Quân Ancestral Father Temple |
| `es` | 🟡 MEDIUM | `blocks[7]` | kiệu bát cống | palanquines de ocho patas | `mistranslation` | 'kiệu bát cống' (8 đòn/8 người khiêng) bị dịch nhầm thành 'de ocho patas' (8 chân). | palanquines de ocho barrotes |
| `ja` | 🟡 MEDIUM | `headings[5..6], blocks[14..15]` | Bảo tàng Hùng Vương / Đền thờ Quốc Tổ Lạc Long Quân | Hùng Vương博物館 / thờ Quốc Tổ Lạc Long Quân祠 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'thờ') với Hán tự tiếng Nhật. | 雄王博物館 / ラク・ロン・クアン国祖祠 |
| `ko` | 🟡 MEDIUM | `headings[5..6], blocks[14..15]` | Bảo tàng Hùng Vương / Đền thờ Quốc Tổ Lạc Long Quân | Hùng Vương 박물관 / thờ Quốc Tổ Lạc Long Quân 사당 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'thờ') với tiếng Hàn. | 흥왕 박물관 / 락롱꾸언 국조 사당 |
| `zh` | 🟡 MEDIUM | `headings[5..6], blocks[14..15]` | Bảo tàng Hùng Vương / Đền thờ Quốc Tổ Lạc Long Quân | Hùng Vương博物馆 / thờ Quốc Tổ Lạc Long Quân庙 | `mixed_script` | Tên địa điểm gần đây trộn tiếng Việt có dấu (gồm cả 'thờ') với chữ Hán. | 雄王博物馆 / 貉龙君国祖庙 |
