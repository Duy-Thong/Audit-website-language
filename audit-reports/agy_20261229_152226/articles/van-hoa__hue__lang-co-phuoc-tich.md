# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-co-phuoc-tich`

- **Route:** `/van-hoa/hue/lang-co-phuoc-tich`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-co-phuoc-tich
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-co-phuoc-tich.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-co-phuoc-tich | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-co-phuoc-tich | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-co-phuoc-tich | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[5], blocks[6], blocks[11]` | hệ thống nhà rường truyền thống | ein System traditioneller Pfahlhäuser | `cultural_mistranslation` | Dịch sai thuật ngữ kiến trúc: 'nhà rường' (nhà gỗ truyền thống Huế) bị dịch nhầm thành 'Pfahlhäuser' (nhà sàn). | traditionelle Holzhäuser (Nhà Rường) |
| `fr` | 🟠 HIGH | `blocks[5], blocks[6], blocks[11]` | hệ thống nhà rường truyền thống | un système de maisons sur pilotis traditionnelles | `cultural_mistranslation` | Dịch sai thuật ngữ kiến trúc: 'nhà rường' (nhà gỗ truyền thống Huế) bị dịch nhầm thành 'maisons sur pilotis' (nhà sàn). | maisons traditionnelles en bois (nhà rường) |
