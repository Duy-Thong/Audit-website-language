# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-phuc-lam`

- **Route:** `/van-hoa/dong-nai/chua-phuc-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-phuc-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-phuc-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-phuc-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-phuc-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[7]` | Chùa Bửu Đức | Bửu Đức寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). **→ Gợi ý:** Sửa thành 'ブウドゥック寺' hoặc '宝徳寺'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Chùa Phúc Lâm tọa lạc tại phường Tam Hiệp, tỉnh Đồng Nai và được thành lập năm 1956. | 푹럼 사원은 동나이성 땀히엡坊에 위치하며 1956년에 창건되었습니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào câu tiếng Hàn. **→ Gợi ý:** Sửa '땀히엡坊' thành '땀히엡 동' hoặc '땀히엡 방'. |
| `zh` | 🟡 MEDIUM | `headings[7]` | Chùa Bửu Đức | Bửu Đức寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' (cũng lặp lại ở blocks[16]). **→ Gợi ý:** Dịch sang Hán tự '宝德寺'. |
