# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/tuong-dai-keo-phao`

- **Route:** `/van-hoa/dien-bien/tuong-dai-keo-phao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/tuong-dai-keo-phao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__tuong-dai-keo-phao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/tuong-dai-keo-phao | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/tuong-dai-keo-phao | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/tuong-dai-keo-phao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/tuong-dai-keo-phao | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | Monument du Traction de Canon - Dien Bien \| Deep Culture | `grammar` | Sai giống ngữ pháp tiếng Pháp: 'traction' là danh từ giống cái nên 'du Traction' sai ngữ pháp (lặp lại ở h1, headings, blocks). | Monument de la Traction de Canon - Dien Bien \| Deep Culture |
| `ja` | 🔵 LOW | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | 砲牽引記念碑 - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tượng đài Kéo Pháo - Điện Biên \| Deep Culture | 포병 견인 기념비 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
