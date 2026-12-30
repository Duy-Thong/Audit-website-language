# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-tu-tam`

- **Route:** `/van-hoa/da-nang/chua-tu-tam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-tu-tam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-tu-tam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-tu-tam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-tu-tam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-tu-tam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-tu-tam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-tu-tam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-tu-tam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-tu-tam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks` | Chùa Từ Tâm / ngôi chùa | Le pagode / un pagode / au pagode / du pagode (13 lần) | `grammar` | Danh từ 'pagode' trong tiếng Pháp là giống cái (féminin), nhưng bản dịch dùng mạo từ/giới từ giống đực (le, un, au, du). | Đổi thành 'la pagode', 'une pagode', 'à la pagode', 'de la pagode'. |
| `ja` | 🔵 LOW | `title` | Chùa Từ Tâm - Đà Nẵng \| Deep Culture | 慈心寺 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Từ Tâm - Đà Nẵng \| Deep Culture | 뚜땀 사원 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
