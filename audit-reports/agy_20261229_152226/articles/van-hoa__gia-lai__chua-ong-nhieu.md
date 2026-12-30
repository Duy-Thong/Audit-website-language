# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-ong-nhieu`

- **Route:** `/van-hoa/gia-lai/chua-ong-nhieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-ong-nhieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-ong-nhieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-ong-nhieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-ong-nhieu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-ong-nhieu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-ong-nhieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-ong-nhieu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-ong-nhieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-ong-nhieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Quy Nhơn, tỉnh Gia Lai | 자라이성 꾸이년坊 박당 거리 253번지 | `mixed_script` | Trộn chữ Hán "坊" vào giữa câu tiếng Hàn thay vì viết Hangul ("방"). | 자라이성 꾸이년 방 박당 거리 253번지 |
| `fr` | 🔵 LOW | `blocks[5]` | từ những cộng đồng cư dân đầu tiên | depuis les premières communautés de habitants | `grammar` | Sai ngữ pháp tiếng Pháp: "de" đứng trước "habitants" (h câm) phải lược âm thành "d'habitants". | depuis les premières communautés d'habitants |
| `ja` | 🔵 LOW | `title` | Chùa Ông Nhiêu - Gia Lai \| Deep Culture | オンニエウ寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Ông Nhiêu - Gia Lai \| Deep Culture | 오 니에우 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
