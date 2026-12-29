# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/lang-hoa-van-thanh`

- **Route:** `/van-hoa/lam-dong/lang-hoa-van-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/lang-hoa-van-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__lang-hoa-van-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/lang-hoa-van-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/lang-hoa-van-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/lang-hoa-van-thanh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/lang-hoa-van-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/lang-hoa-van-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/lang-hoa-van-thanh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/lang-hoa-van-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[6]` | ...như hồng nhung, hồng phấn, hồng vàng và hồng cánh sen. | ...wie Samtrose, Zartrosa, Gelbrosa und Lotosrosa. | `mistranslation` | Confused 'hồng' (rose) with the color 'rosa' (pink), turning 'hồng vàng' (yellow rose) into 'Gelbrosa' (yellow-pink). | ...wie Samtrose, zartrosa Rose, gelbe Rose und Lotosrose. |
| `ko` | 🔵 LOW | `blocks[6]` | ...nhiều giống hoa có màu sắc phong phú như hồng nhung, hồng phấn, hồng vàng và hồng cánh sen. | ...홍융, 분홍, 노랑, 연꽃잎 장미 등 다양한 색상의 품종을 탄생시켰습니다. | `mistranslation` | 'hồng nhung' (velvet red rose) is left as Sino-Korean phonetic '홍융', which is not a standard Korean term. | ...벨벳 장미, 분홍 장미, 노랑 장미, 연꽃잎 장미... |
