# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-vom`

- **Route:** `/van-hoa/thanh-hoa/chua-vom`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-vom
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-vom.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-vom | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-vom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-vom | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-vom | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-vom | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-vom | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-vom | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[13], blocks[20]` | Chùa Thanh Hà | 清化寺 | `wrong_proper_name` | Dịch sai tên địa danh: 'Thanh Hà' bị dịch nhầm thành '清化' (Thanh Hóa). | Sửa thành '清河寺'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đông Sơn Cổ Tự / Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Đông Sơn Cổ Tự / Trúc Lâm Hàm Rồng禅寺 / Voi寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin với CJK. | Dịch/phiên âm đồng nhất: '東山古寺', 'チュック・ラム・ハムロン禅寺', 'ヴォイ寺'. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đông Sơn Cổ Tự / Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Đông Sơn Cổ Tự / Trúc Lâm Hàm Rồng 선사 / Voi 사찰 | `untranslated_or_mixed_hangul` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin với tiếng Hàn. | Phiên âm Hangul đồng nhất: '동선고사', '쭉럼 함롱 선사', '쭈아보이'. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Đông Sơn Cổ Tự / Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Đông Sơn Cổ Tự / Trúc Lâm Hàm Rồng禅院 / Voi寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin với chữ Hán. | Dịch sang chữ Hán: '东山古寺', '含龙竹林禅院', '象寺'. |
| `de` | 🔵 LOW | `headings[9..10], blocks[16..17]` | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Thiền viện', 'Chùa') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Zen-Kloster Trúc Lâm Hàm Rồng', 'Elefantenpagode'. |
| `es` | 🔵 LOW | `headings[9..10], blocks[16..17]` | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Thiền viện', 'Chùa') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Monasterio Zen Trúc Lâm Hàm Rồng', 'Pagoda del Elefante'. |
| `fr` | 🔵 LOW | `headings[9..10], blocks[16..17]` | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | Thiền viện Trúc Lâm Hàm Rồng / Chùa Voi | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Thiền viện', 'Chùa') trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Monastère zen Trúc Lâm Hàm Rồng', 'Pagode de l'Éléphant'. |
