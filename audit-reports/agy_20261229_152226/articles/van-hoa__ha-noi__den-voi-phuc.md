# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-voi-phuc`

- **Route:** `/van-hoa/ha-noi/den-voi-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-voi-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-voi-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-voi-phuc | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-voi-phuc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[4]` | số 362 phố Kim Mã, phường Giảng Võ, thành phố Hà Nội | 하노이시 자잉보坊 낌마 거리 362번지 | `mixed_script` | Trộn chữ Hán '坊' vào giữa câu tiếng Hàn (Hán lẫn Hàn). | 하노이시 자잉보동 낌마 거리 362번지 |
| `ko` | 🔵 LOW | `title` | Đền Voi Phục - Hà Nội \| Deep Culture | 보이푹 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
