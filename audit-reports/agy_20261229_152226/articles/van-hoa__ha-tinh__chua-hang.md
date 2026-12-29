# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-hang`

- **Route:** `/van-hoa/ha-tinh/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-hang | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `title` | Chùa Hang - Hà Tĩnh \| Deep Culture | 香寺 - 河静 \| Deep Culture | `proper_noun_error` | Dich sai ten Chua Hang thanh 香寺 (Chua Huong) xuyen suot bai tieng Trung. **→ Gợi ý:** Doi 香寺 thanh 洞寺 hoac 杭寺 (Chua Hang) trong toan bai. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | mở ra không gian khoáng đạt, trong lành. Chính cảnh quan này khiến Chùa Hang được ví như “Đà Lạt thu nhỏ” giữa Hà Tĩnh. | 河静香寺最独特之处在于建筑与自然的融合。三宝殿恰好置于天然岩洞之中，前方展开绿色山谷与松林。上山之路沿山腰蜿蜒，越往高处，空间越显开阔清新。正因这一景观，香寺被誉为河静版的“小达拉”。 | `proper_noun_error` | Dich sai dia danh Da Lat thanh 达拉 (Dalat phai la 大叻). **→ Gợi ý:** Doi 小达拉 thanh 小大叻. |
