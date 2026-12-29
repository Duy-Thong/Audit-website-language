# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh`

- **Route:** `/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lang-nghe-det-chieu-coi-nga-son-net-son-van-hoa-xu-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `title, h1, headings[0], blocks[2]` | Nga Sơn | ナーソン村のイグサ筵織り職人村：タインホア地方の文化的輝き | `wrong_place_name` | Phiên âm sai địa danh 'Nga Sơn' thành 'ナーソン' (Na Son), không khớp với 'ガーソン' (Ga Son) dùng ở các đoạn thân bài. | Sửa 'ナーソン' thành 'ガーソン'. |
| `ja` | 🟡 MEDIUM | `blocks[21]` | nghề dệt chiếu cói Nga Sơn... sản phẩm cói Nga Sơn | ガマのござ織りのガーソン村... 地元のガマから... ガーソン村のガマ製品 | `wrong_term` | Đoạn cuối đổi từ 'イグサ' (cói/lác) sang 'ガマ' (cỏ nến/bồ hoàng - loài thực vật khác) và đổi văn phong sang です/ます. | Thống nhất dùng 'イグサ' (hoặc 'イグサ筵') như các đoạn trên. |
| `zh` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Nga Sơn | 娥山蒲草席编织村：清化沿海地区的文化瑰宝 | `inconsistent_terminology` | Dùng '娥山' ở tiêu đề nhưng toàn bộ phần description và thân bài lại dùng '俄山' (và các xã 俄清、俄新、俄莲...). | Thống nhất dùng '俄山' hoặc '娥山' xuyên suốt cả bài. |
