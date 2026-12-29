# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/den-yen-due`

- **Route:** `/van-hoa/nghe-an/den-yen-due`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/den-yen-due
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__den-yen-due.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/den-yen-due | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/den-yen-due | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/den-yen-due | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/den-yen-due | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/den-yen-due | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/den-yen-due | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/den-yen-due | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | Đền Yên Duệ thuộc khối Yên Duệ, phường Thành Vinh, tỉnh Nghệ An. | 옌주에 사원은 응에안성 타인빈坊 옌주에 구역에 속해 있습니다. | `mixed_script` | Trộn chữ Hán '坊' vào văn bản tiếng Hàn (cũng lặp lại với '동빈坊' ở blocks[8], blocks[11], blocks[13]). | 옌주에 사원은 응에안성 타인빈프엉 옌주에 구역에 속해 있습니다. |
| `ja` | 🔵 LOW | `title` | Đền Yên Duệ - Nghệ An \| Deep Culture | イエンズエ寺 - ゲアン省 \| Deep Culture | `cultural_term` | Dùng hậu tố '寺' (chùa Phật giáo) cho 'Đền Yên Duệ' (đền thờ tướng Nguyễn Quý Công và Thành hoàng). | イエンズエ廟 - ゲアン省 \| Deep Culture |
