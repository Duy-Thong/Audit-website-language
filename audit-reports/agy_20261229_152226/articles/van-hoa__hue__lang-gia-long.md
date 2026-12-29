# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-gia-long`

- **Route:** `/van-hoa/hue/lang-gia-long`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-gia-long
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-gia-long.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-gia-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-gia-long | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-gia-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-gia-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-gia-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-gia-long | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-gia-long | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[10]` | với trung tâm là điện Minh Thành, nơi thờ vua Gia Long và Thừa Thiên Cao Hoàng hậu. | con el centro en el điện Minh Thành, lugar de culto al rey Gia Long y a la emperatriz Thừa Thiên Cao Hoàng hậu. | `leftover_vietnamese` | Từ tiếng Việt 'điện' (với chữ đ) bị sót lại nguyên văn trong câu tiếng Tây Ban Nha. | con el centro en el Palacio Minh Thành (o Templo Minh Thành)... |
| `ja` | 🔵 LOW | `blocks[4], blocks[17]` | Nằm giữa vùng đồi núi rộng lớn... giữa thiên nhiên rộng lớn của vùng đất Huế. | 「フエ市キムロン坊ディンモン村の広大な丘陵地帯に...痕跡を残した方法でもあります。」 | `formatting_artifact` | Toàn bộ 14 đoạn thân bài tiếng Nhật bị bọc trong cặp dấu ngoặc kép thừa 「...」 (mở ở blocks[4] và đóng ở blocks[17]). | Xóa dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[17]. |
