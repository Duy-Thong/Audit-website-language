# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-phuc-lam`

- **Route:** `/van-hoa/dong-nai/chua-phuc-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-phuc-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-phuc-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[16]` | Chùa Bửu Đức | Bửu Đức Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Đức' \| Thực tế='Bửu Đức Pagoda' \| Chuẩn H1='Buu Duc Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[7]` | Chùa Bửu Đức | Bửu Đức寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Sửa thành 'ブウドゥック寺' hoặc '宝徳寺'. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Bửu Đức | Bửu Đức 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Bửu, Đức) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Chùa Bửu Đức | Bửu Đức 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Bửu Đức' \| Thực tế='Bửu Đức 사찰' \| Chuẩn H1='부득사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Phúc Lâm tọa lạc tại phường Tam Hiệp, tỉnh Đồng Nai và được thành lập năm 1956. | 푹럼 사원은 동나이성 땀히엡坊에 위치하며 1956년에 창건되었습니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. | Sửa '땀히엡坊' thành '땀히엡 동' hoặc '땀히엡 방'. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Văn Miếu Trấn Biên | Văn Miếu Trấn Biên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Văn, Miếu, Trấn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Khu di tích lịch sử Đình Tân Lân | Khu di tích lịch sử Đình Tân Lân | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (lịch, sử, Đình) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Chùa Bửu Đức | Bửu Đức寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). | Dịch sang Hán tự '宝德寺'. |
| `ja` | 🔵 LOW | `title` | Chùa Phúc Lâm - Đồng Nai \| Deep Culture | フック・ラム寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Phúc Lâm - Đồng Nai \| Deep Culture | 푹럼 사원 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
