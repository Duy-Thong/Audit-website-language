# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam`

- **Route:** `/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__dai-tuong-niem-me-viet-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/dai-tuong-niem-me-viet-nam | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[11], blocks[20]` | Chùa Thanh Hà | 清化寺 | `wrong_proper_name` | Dịch sai tên địa danh: 'Thanh Hà' bị dịch nhầm thành '清化' (Thanh Hóa). | Sửa thành '清河寺'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Thiền viện Trúc Lâm Hàm Rồng / Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa | Trúc Lâm Hàm Rồng禅寺 / Đông Sơn Cổ Tự / Thanh Hóa博物館 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với CJK. | Dịch/phiên âm đồng nhất: 'チュック・ラム・ハムロン禅寺', '東山古寺', 'タインホア博物館'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Hàm Rồng, tỉnh Thanh Hóa | 타인호아성 함롱坊에 속한 | `mixed_script` | Trộn chữ Hán '坊' trực tiếp vào câu tiếng Hàn thay vì phiên âm Hangul. | Sửa thành '함롱방'. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Thiền viện Trúc Lâm Hàm Rồng / Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa | Trúc Lâm Hàm Rồng 선사 / Đông Sơn Cổ Tự / Thanh Hóa 박물관 | `untranslated_or_mixed_hangul` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với tiếng Hàn. | Phiên âm Hangul đồng nhất: '쭉럼 함롱 선사', '동선고사', '타인호아 박물관'. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Thiền viện Trúc Lâm Hàm Rồng / Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa | Trúc Lâm Hàm Rồng禅院 / Đông Sơn Cổ Tự / Thanh Hóa博物馆 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với chữ Hán. | Dịch sang chữ Hán: '含龙竹林禅院', '东山古寺', '清化博物馆'. |
| `de` | 🔵 LOW | `headings[8,10], blocks[17,19]` | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | `untranslated_nearby_place` | Tên địa điểm trong Địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch. | Dịch thành 'Zen-Kloster Trúc Lâm Hàm Rồng', 'Thanh-Hóa-Museum'. |
| `es` | 🔵 LOW | `headings[8,10], blocks[17,19]` | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | `untranslated_nearby_place` | Tên địa điểm trong Địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch. | Dịch thành 'Monasterio Zen Trúc Lâm Hàm Rồng', 'Museo de Thanh Hóa'. |
| `fr` | 🔵 LOW | `headings[8,10], blocks[17,19]` | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | Thiền viện Trúc Lâm Hàm Rồng / Bảo tàng Thanh Hóa | `untranslated_nearby_place` | Tên địa điểm trong Địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch. | Dịch thành 'Monastère zen Trúc Lâm Hàm Rồng', 'Musée de Thanh Hóa'. |
