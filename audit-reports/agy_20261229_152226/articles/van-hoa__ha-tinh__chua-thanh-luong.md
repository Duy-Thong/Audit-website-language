# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-thanh-luong`

- **Route:** `/van-hoa/ha-tinh/chua-thanh-luong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-thanh-luong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-thanh-luong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-thanh-luong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-thanh-luong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-thanh-luong | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟡 MEDIUM | `blocks[8]` | khánh thành Đại Hùng Bảo điện | le Grand Bouddha Hall (Đại Hùng Bảo điện) | `mixed_language` | Lẫn từ tiếng Anh 'Hall' trong câu tiếng Pháp. | Sửa thành 'la Grande Salle du Bouddha (Đại Hùng Bảo điện)'. |
| `zh` | 🟡 MEDIUM | `blocks[2]` | Chùa Thanh Lương | 清良寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='清良寺' \| Chuẩn H1='清凉寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🔵 LOW | `blocks[9]` | lầu chuông, lầu trống | el campanario, el tambor | `mistranslation` | Thiếu chữ 'torre del' cho 'lầu trống', chỉ dịch thành 'cái trống' (el tambor). | Sửa thành 'el campanario, la torre del tambor'. |
| `ko` | 🔵 LOW | `title` | Chùa Thanh Lương - Hà Tĩnh \| Deep Culture | 타인르엉 사원 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
