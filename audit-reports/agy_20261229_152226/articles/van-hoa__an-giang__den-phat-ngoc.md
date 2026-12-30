# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/den-phat-ngoc`

- **Route:** `/van-hoa/an-giang/den-phat-ngoc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/den-phat-ngoc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__den-phat-ngoc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/den-phat-ngoc | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/den-phat-ngoc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/den-phat-ngoc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Vĩnh Tế, tỉnh An Giang | in der Vinh-Te-Ward, Provinz An Giang | `unnatural_phrasing` | Để nguyên từ tiếng Anh 'Ward' chưa dịch trong câu tiếng Đức. | im Stadtbezirk Vĩnh Tế, Provinz An Giang |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Vĩnh Tế, tỉnh An Giang | 안장성 빈테坊에 속한 | `unnatural_phrasing` | Lẫn ký tự Hán tự '坊' trong văn bản tiếng Hàn. | 안장성 빈테방(프엉)에 속한 |
| `ja` | 🔵 LOW | `title` | Đền Phật Ngọc - An Giang \| Deep Culture | 玉仏寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Đền Phật Ngọc - An Giang \| Deep Culture | 옥불사 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
