# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/tinh-xa-ngoc-giang`

- **Route:** `/van-hoa/an-giang/tinh-xa-ngoc-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/tinh-xa-ngoc-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__tinh-xa-ngoc-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/tinh-xa-ngoc-giang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/tinh-xa-ngoc-giang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[11]` | không gian tu học được duy trì qua nhiều thế hệ | 以及历经多代 maintained 的修行空间 | `unnatural_phrasing` | Sót từ tiếng Anh 'maintained' trong câu tiếng Trung. | 以及历经多代延续至今的修行空间 |
| `de` | 🟡 MEDIUM | `description` | Tịnh xá Ngọc Giang là chốn tu học an yên | ist die Buddhistisches Kloster Ngọc Giang ein friedlicher Ort | `unnatural_phrasing` | Sai giống ngữ pháp tiếng Đức: 'die Buddhistisches Kloster'. | ist das Buddhistische Kloster Ngọc Giang ein friedlicher Ort |
| `ko` | 🟡 MEDIUM | `blocks[7]` | do Nhị Tổ Giác Chánh và Trưởng lão Giác Như dẫn đoàn | 이조 각찐과 장로 각니가 이끄는 유랑 승단이 | `mistranslated` | Phiên âm sai pháp danh Giác Chánh (각찐) và Giác Như (각니). | 이조 각짜인(Giác Chánh)과 장로 각녀(Giác Như)가 이끄는 |
| `ja` | 🔵 LOW | `title` | Tịnh Xá Ngọc Giang - An Giang \| Deep Culture | ティンサー・ゴックザン - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Tịnh Xá Ngọc Giang - An Giang \| Deep Culture | 정사 응옥장 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
