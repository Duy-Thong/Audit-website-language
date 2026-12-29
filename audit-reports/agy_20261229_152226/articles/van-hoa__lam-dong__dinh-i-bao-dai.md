# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/dinh-i-bao-dai`

- **Route:** `/van-hoa/lam-dong/dinh-i-bao-dai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/dinh-i-bao-dai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__dinh-i-bao-dai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/dinh-i-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/dinh-i-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/dinh-i-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/dinh-i-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/dinh-i-bao-dai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/dinh-i-bao-dai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/dinh-i-bao-dai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `title, h1, headings[0], blocks[2,4-9]` | Dinh I Bảo Đại / Dinh Gia Long | Casa comunal I Bảo Đại / Casa comunal Gia Long | `cultural_mistranslation` | 'Dinh' here refers to a royal palace/mansion, not a Vietnamese village communal house ('đình làng' = casa comunal). | Palacio I Bảo Đại / Palacio Gia Long (or Dinh I Bảo Đại) |
| `fr` | 🔵 LOW | `description` | Ẩn mình giữa rừng thông xanh mát, Dinh I Bảo Đại nổi bật... | Nichée au milieu d'une forêt de pins verdoyante, le Palais I Bảo Đại se distingue... | `grammar_error` | Participle 'Nichée' is feminine singular while its subject 'le Palais I Bảo Đại' is masculine singular. | Niché au milieu d'une forêt de pins verdoyante, le Palais I Bảo Đại se distingue... |
