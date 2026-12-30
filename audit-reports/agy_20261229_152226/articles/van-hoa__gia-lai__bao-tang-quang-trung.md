# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/bao-tang-quang-trung`

- **Route:** `/van-hoa/gia-lai/bao-tang-quang-trung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/bao-tang-quang-trung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__bao-tang-quang-trung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/bao-tang-quang-trung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/bao-tang-quang-trung | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/bao-tang-quang-trung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/bao-tang-quang-trung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `description` | cách trung tâm Quy Nhơn khoảng 45–50km | 꾸이년 중심지에서 약 4550km 떨어져 있습니다. | `number_error` | Mất dấu gạch nối trong khoảng cách '45–50km', biến thành '4550km' (sai số liệu nghiêm trọng). | Sửa '4550km' thành '45~50km'. |
| `de` | 🔵 LOW | `blocks[7]` | Được xếp hạng di tích quốc gia đặc biệt vào năm 2014 | Seit 2014 als nationales Sondendenkmal eingestuft | `typo` | Lỗi chính tả tiếng Đức 'Sondendenkmal' (thiếu chữ 'r', đúng là 'Sonderdenkmal'). | Sửa 'Sondendenkmal' thành 'Sonderdenkmal'. |
| `ja` | 🔵 LOW | `title` | Bảo tàng Quang Trung - Gia Lai \| Deep Culture | クアン・チュン博物館 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Quang Trung - Gia Lai \| Deep Culture | 꽝쭝 박물관 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
