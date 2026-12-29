# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-bao-ha`

- **Route:** `/van-hoa/lao-cai/den-bao-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-bao-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-bao-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-bao-ha | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-bao-ha | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Đền thờ Thần Vệ Quốc Hoàng Bảy | 祠は、敵と戦った功績により人々から敬われている神威国ホアンバイを祀っています。 | `mistranslation` | Dịch sai chữ Hán 'Vệ quốc' (衛国/護国 - bảo vệ đất nước) thành '威国' (Uy quốc). | 護国神ホアンバイ（または衛国神ホアンバイ） |
| `ja` | 🟠 HIGH | `headings[2]` | Đền Bảo Hà – Nơi lưu giữ tín ngưỡng Thần Vệ quốc Hoàng Bảy | バオハー祠 – 神威国ホアンバイの信仰を伝える場所 | `mistranslation` | Dùng sai chữ Hán '神威国' cho 'Thần Vệ quốc' (cũng lặp lại ở headings[3], blocks[4], blocks[5], blocks[6]). | バオハー祠 – 護国神ホアンバイの信仰を伝える場所 |
