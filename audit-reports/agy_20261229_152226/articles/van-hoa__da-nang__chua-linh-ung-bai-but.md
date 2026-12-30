# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-linh-ung-bai-but`

- **Route:** `/van-hoa/da-nang/chua-linh-ung-bai-but`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-linh-ung-bai-but
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-linh-ung-bai-but.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-linh-ung-bai-but | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-linh-ung-bai-but | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-linh-ung-bai-but | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-linh-ung-bai-but | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `description` | Chùa Linh Ứng Bãi Bụt tọa lạc trên bán đảo Sơn Trà... | Le pagode Linh Ứng Bãi Bụt est situé sur la péninsule de Sơn Trà... | `grammar` | 'pagode' trong tiếng Pháp là danh từ giống cái (la pagode), dùng 'Le pagode' / 'du pagode' là sai ngữ pháp (lặp lại ở blocks[4,5,8,9,11]). | Đổi 'Le pagode' thành 'La pagode', 'du pagode' thành 'de la pagode' và chia tính từ giống cái. |
| `ja` | 🔵 LOW | `title` | Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture | リンウン寺 - バーイブット - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Linh Ứng - Bãi Bụt - Đà Nẵng \| Deep Culture | 린응 사원 - 바이붓 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
