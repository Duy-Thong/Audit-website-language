# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-phat-an`

- **Route:** `/van-hoa/dong-thap/chua-phat-an`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-phat-an
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-phat-an.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-phat-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-phat-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-phat-an | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-phat-an | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-phat-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-phat-an | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-phat-an | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `description` | Khởi dựng năm 1950, chùa là trụ sở của Trường Trung cấp Phật... | 该寺始建于1950年，是佛学院中级佛学院的所在地 | `dịch sai nghĩa` | Lặp cụm từ lỗi '佛学院中级佛学院' (Phật học viện Trung cấp Phật học viện). | Sửa thành '是中级佛学院的所在地'. |
| `ja` | 🔵 LOW | `title` | Chùa Phật Ân - Đồng Tháp \| Deep Culture | 仏恩寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Phật Ân - Đồng Tháp \| Deep Culture | 팟안 사원 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
