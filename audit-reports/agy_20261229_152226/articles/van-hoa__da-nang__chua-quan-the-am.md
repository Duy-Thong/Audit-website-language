# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/da-nang/chua-quan-the-am`

- **Route:** `/van-hoa/da-nang/chua-quan-the-am`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/da-nang/chua-quan-the-am
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__da-nang__chua-quan-the-am.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/da-nang/chua-quan-the-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/da-nang/chua-quan-the-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/da-nang/chua-quan-the-am | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/da-nang/chua-quan-the-am | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/da-nang/chua-quan-the-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/da-nang/chua-quan-the-am | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/da-nang/chua-quan-the-am | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description` | Khởi dựng năm 1957 bởi Hòa thượng... | Die Pagode Quán Thế Âm ist ein renommiertes buddhistisches Zentrum am Fuße des Kim Sơn Berges... | `omission` | Bản dịch tiếng Đức bỏ sót năm khởi dựng 1957 có trong bản tiếng Việt. | Bổ sung thông tin năm khởi dựng 1957 (1957 gegründet...) vào description. |
| `en` | 🟡 MEDIUM | `description` | Khởi dựng năm 1957 bởi Hòa thượng... | Quan The Am Pagoda is a renowned Buddhist center located at the foot of Kim Son Mountain... | `omission` | Bản dịch tiếng Anh bỏ sót năm khởi dựng 1957 có trong bản tiếng Việt. | Bổ sung thông tin năm khởi dựng 1957 (Founded in 1957...) vào description. |
| `fr` | 🟡 MEDIUM | `description` | Khởi dựng năm 1957 bởi Hòa thượng... | La pagode Quán Thế Âm est un centre bouddhique renommé situé au pied de la montagne Kim Sơn... | `omission` | Bản dịch tiếng Pháp bỏ sót năm khởi dựng 1957 có trong bản tiếng Việt. | Bổ sung thông tin năm khởi dựng 1957 (Fondée en 1957...) vào description. |
| `ja` | 🔵 LOW | `title` | Chùa Quán Thế Âm - Đà Nẵng \| Deep Culture | 観世音寺 - ダナン \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Quán Thế Âm - Đà Nẵng \| Deep Culture | 꽌테암 사원 - 다낭 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
