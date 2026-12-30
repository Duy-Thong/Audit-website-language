# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-giac-hai`

- **Route:** `/van-hoa/gia-lai/chua-giac-hai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-giac-hai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-giac-hai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-giac-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-giac-hai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-giac-hai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-giac-hai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-giac-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-giac-hai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-giac-hai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `headings[2]` | Chùa Giác Hải – Không gian Phật giáo giữa làng biển Nhơn Lý | 觉海寺——归仁东海渔村中的佛教空间 | `wrong_entity_name` | Dịch 'làng biển Nhơn Lý' thành '归仁东海渔村' (làng chài Quy Nhơn Đông) thay vì '仁里渔村'; lỗi lặp lại ở blocks[4]. | Sửa '归仁东海渔村' thành '仁里渔村'. |
| `ja` | 🔵 LOW | `title` | Chùa Giác Hải - Gia Lai \| Deep Culture | ザック・ハイ寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Giác Hải - Gia Lai \| Deep Culture | 자각해 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
