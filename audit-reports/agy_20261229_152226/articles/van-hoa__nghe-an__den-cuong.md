# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-cuong`

- **Route:** `/van-hoa/nghe-an/den-cuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-cuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-cuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-cuong | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-cuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[7], blocks[13]` | Khi đến khu vực núi Mộ Dạ, sát biển Cửa Hiền ngày nay... | 現在の門海口に近いモダ山の地域に到着したとき... | `wrong_place_name` | Địa danh 'Cửa Hiền' bị dịch sai thành '門海口', làm mất hoàn toàn tên riêng 'Hiền'. | Sửa '門海口' thành 'クアヒエン' hoặc 'ヒエン海口'. |
| `ja` | 🔵 LOW | `blocks[5], blocks[7], blocks[14]` | ...những năm tháng cuối cùng của nhà nước Âu Lạc... | この寺は、瓯雒国の最後の年月に関する伝説と... | `mixed_script` | Dùng chữ Hán giản thể '瓯' thay vì chữ Kanji Nhật '甌' hoặc katakana cho 'Âu Lạc'. | Sửa '瓯雒' thành '甌雒' hoặc 'アウラック'. |
