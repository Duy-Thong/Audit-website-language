# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/chua-voi`

- **Route:** `/van-hoa/thanh-hoa/chua-voi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/chua-voi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__chua-voi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/chua-voi | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/chua-voi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/chua-voi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/chua-voi | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/chua-voi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/chua-voi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/chua-voi | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[11], blocks[20]` | Chùa Thanh Hà | 清化寺 | `wrong_proper_name` | Dịch sai tên địa danh: 'Thanh Hà' bị dịch nhầm thành '清化' (Thanh Hóa). | Sửa thành '清河寺'. |
| `de` | 🟡 MEDIUM | `blocks[11]` | Bia đá còn lưu giữ tại chùa là một trong những dấu tích... | Der in der Pagode erhaltene Steinstele ist eine der Spuren... | `grammar_error` | Sai giống ngữ pháp tiếng Đức: 'Steinstele' là giống cái (die), không dùng mạo từ 'Der'. | Sửa thành 'Die in der Pagode erhaltene Steinstele...'. |
| `ja` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[7]` | thời Lê Trung Hưng | 黎中兴期 | `mixed_script` | Dùng chữ Hán giản thể '兴' của tiếng Trung thay vì Kanji Nhật '興'. | Sửa thành '黎中興期'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa / Chùa Đại Bi | Đông Sơn Cổ Tự / Thanh Hóa博物館 / Đại Bi寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với CJK. | Dịch hoặc phiên âm katakana đồng nhất: '東山古寺' (ドンソン古寺), 'タインホア博物館', 'ダイビー寺' (大悲寺). |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa / Chùa Đại Bi | Đông Sơn Cổ Tự / Thanh Hóa 박물관 / Đại Bi 사찰 | `untranslated_or_mixed_hangul` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với tiếng Hàn. | Phiên âm Hangul đồng nhất: '동선고사', '타인호아 박물관', '다이비 사찰' (hoặc '대비사'). |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[17..19]` | Đông Sơn Cổ Tự / Bảo tàng Thanh Hóa / Chùa Đại Bi | Đông Sơn Cổ Tự / Thanh Hóa博物馆 / Đại Bi寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây còn sót tiếng Việt có dấu hoặc trộn Latin có dấu với chữ Hán. | Dịch sang chữ Hán: '东山古寺', '清化博物馆', '大悲寺'. |
| `de` | 🔵 LOW | `headings[9..10,12], blocks[18..19,21]` | Bảo tàng Thanh Hóa / Chùa Đại Bi / Thiền viện Trúc Lâm Hàm Rồng | Bảo tàng Thanh Hóa / Chùa Đại Bi / Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Bảo tàng', 'Chùa', 'Thiền viện') trong Địa điểm gần đây chưa được dịch sang tiếng Đức. | Dịch thành 'Thanh-Hóa-Museum', 'Pagode Đại Bi', 'Zen-Kloster Trúc Lâm Hàm Rồng'. |
| `es` | 🔵 LOW | `headings[9..10], blocks[18..19]` | Bảo tàng Thanh Hóa / Chùa Đại Bi | Bảo tàng Thanh Hóa / Chùa Đại Bi | `untranslated_nearby_place` | Tên địa điểm trong Địa điểm gần đây vẫn để nguyên tiếng Việt chưa dịch. | Dịch thành 'Museo de Thanh Hóa', 'Pagoda Đại Bi'. |
| `fr` | 🔵 LOW | `headings[9..10,12], blocks[18..19,21]` | Bảo tàng Thanh Hóa / Chùa Đại Bi / Thiền viện Trúc Lâm Hàm Rồng | Bảo tàng Thanh Hóa / Chùa Đại Bi / Thiền viện Trúc Lâm Hàm Rồng | `untranslated_nearby_place` | Các danh từ chung tiếng Việt ('Bảo tàng', 'Chùa', 'Thiền viện') trong Địa điểm gần đây chưa được dịch sang tiếng Pháp. | Dịch thành 'Musée de Thanh Hóa', 'Pagode Đại Bi', 'Monastère zen Trúc Lâm Hàm Rồng'. |
