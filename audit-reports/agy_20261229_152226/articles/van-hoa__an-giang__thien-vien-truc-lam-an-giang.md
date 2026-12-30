# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/thien-vien-truc-lam-an-giang`

- **Route:** `/van-hoa/an-giang/thien-vien-truc-lam-an-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/thien-vien-truc-lam-an-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__thien-vien-truc-lam-an-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[10]` | không gian thiền môn lắng đọng | un espacio de puerta zen sereno | `cultural_term_error` | Dịch máy 'thiền môn' thành 'puerta zen' (cánh cửa thiền). | un espacio monástico zen sereno |
| `ja` | 🔵 LOW | `title` | Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture | ティエン・ヴィエン・チュック・ラム・アンザン - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture | 티엔비엔 쭉럼 안장 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
