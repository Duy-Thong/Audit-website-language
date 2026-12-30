# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/den-co-tien`

- **Route:** `/van-hoa/thanh-hoa/den-co-tien`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/den-co-tien
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__den-co-tien.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-co-tien | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/den-co-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/den-co-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/den-co-tien | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-co-tien | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/den-co-tien | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/den-co-tien | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[7]` | Cảm phục tấm lòng cứu người, nhân dân địa phương đã lập đền phụng thờ | Admiration pour leur dévouement à sauver des vies, les habitants locaux ont construit un temple | `grammar_error` | Thiếu giới từ hoặc phân từ đầu câu ('Admiration pour...' đứng trơ trọi, sai ngữ pháp tiếng Pháp). | Sửa thành 'Par admiration pour leur dévouement...' hoặc 'Admirant leur dévouement...'. |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Thiên Phúc寺 / Đại Bi寺 / Thanh Hà寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán. | Dịch/phiên âm đồng nhất: 'ティエンフック寺', 'ダイビー寺', 'タインハー寺'. |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Thiên Phúc 사찰 / Đại Bi 사찰 / Thanh Hà 사찰 | `untranslated_or_mixed_hangul` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với tiếng Hàn. | Phiên âm Hangul đồng nhất: '티엔푹 사찰', '다이비 사찰', '타인하 사찰'. |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Thiên Phúc寺 / Đại Bi寺 / Thanh Hà寺 | `untranslated_or_mixed_cjk` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán. | Dịch sang chữ Hán: '天福寺', '大悲寺', '清河寺'. |
| `de` | 🔵 LOW | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung tiếng Việt 'Chùa' trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagode Thiên Phúc', 'Pagode Đại Bi', 'Pagode Thanh Hà'. |
| `es` | 🔵 LOW | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung tiếng Việt 'Chùa' trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagoda Thiên Phúc', 'Pagoda Đại Bi', 'Pagoda Thanh Hà'. |
| `fr` | 🔵 LOW | `headings[8..10], blocks[15..17]` | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | Chùa Thiên Phúc / Chùa Đại Bi / Chùa Thanh Hà | `untranslated_nearby_place` | Danh từ chung tiếng Việt 'Chùa' trong Địa điểm gần đây chưa được dịch. | Dịch thành 'Pagode Thiên Phúc', 'Pagode Đại Bi', 'Pagode Thanh Hà'. |
