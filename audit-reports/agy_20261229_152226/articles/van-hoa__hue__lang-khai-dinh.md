# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-khai-dinh`

- **Route:** `/van-hoa/hue/lang-khai-dinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-khai-dinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-khai-dinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-khai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-khai-dinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-khai-dinh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-khai-dinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-khai-dinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-khai-dinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-khai-dinh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[11]` | Bên dưới Bửu án là mộ phần của vua Khải Định | 보개 아래에는 카이딘 황제의 묘소가 있어 | `mistranslation` | Nhầm 'Bửu án' (보안) thành '보개' (Bửu tán). | 보안 아래에는 카이딘 황제의 묘소가 있어 |
| `ko` | 🟡 MEDIUM | `blocks[4]` | nay thuộc phường Thủy Xuân, thành phố Huế | 현재 후에시 투이쑤언坊에 위치한 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hangul). | 현재 후에시 투이쑤언방에 위치한 |
| `de` | 🔵 LOW | `blocks[9]` | bát bửu und vielen traditionellen Motiven | Blumen und Blättern, bát bửu und vielen traditionellen Motiven. | `leftover_vietnamese` | Sót thuật ngữ tiếng Việt 'bát bửu' chưa dịch trong câu tiếng Đức. | den Acht Kostbarkeiten (bát bửu) |
| `es` | 🔵 LOW | `blocks[9]` | bát bửu y muchos otros motivos tradicionales | flores, hojas, bat buu y muchos otros motivos tradicionales. | `leftover_vietnamese` | Sót thuật ngữ tiếng Việt 'bat buu' chưa dịch trong câu tiếng Tây Ban Nha. | los ocho tesoros (bát bửu) |
| `fr` | 🔵 LOW | `blocks[9]` | bát bửu và nhiều mô típ truyền thống | de fleurs et de feuilles, de bát bửu et de nombreux motifs traditionnels. | `leftover_vietnamese` | Sót thuật ngữ tiếng Việt 'bát bửu' chưa dịch trong câu tiếng Pháp. | des huit trésors (bát bửu) |
| `ja` | 🔵 LOW | `blocks[4], blocks[16]` | Nằm trên triền núi Châu Chữ... di sản Cố đô Huế. | 「チュウチュウ山の斜面...芸術的痕跡の一つを生み出しています。」 | `formatting_artifact` | Toàn bộ thân bài tiếng Nhật bị bọc trong cặp dấu ngoặc kép thừa 「...」 ở blocks[4] và blocks[16]. | Xóa dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[16]. |
