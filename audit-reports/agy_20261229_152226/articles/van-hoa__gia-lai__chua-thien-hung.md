# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-thien-hung`

- **Route:** `/van-hoa/gia-lai/chua-thien-hung`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-thien-hung
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-thien-hung.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-thien-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-thien-hung | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-thien-hung | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-thien-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-thien-hung | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-thien-hung | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-thien-hung | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `headings[4], blocks[10]` | Đại Bảo Tháp Thiên Ứng | Der Große Bảo Tháp Thiên Hưng | `wrong_name` | Sai tên bảo tháp: 'Thiên Ứng' bị đổi thành 'Thiên Hưng' (tên chùa), đồng thời sót từ 'Bảo Tháp' chưa dịch. | Sửa thành 'Der Große Stupa Thiên Ứng'. |
| `ja` | 🟡 MEDIUM | `blocks[10]` | 18 tượng A La Hán bằng đá sa thạch nguyên khối | 18体の一木造砂岩阿羅漢像 | `mistranslation` | '一木造' nghĩa là tạc từ một khối gỗ, mâu thuẫn với '砂岩' (đá sa thạch) khi dịch 'đá sa thạch nguyên khối'. | Sửa thành '18体の一塊の砂岩から彫られた阿羅漢像'. |
| `ja` | 🔵 LOW | `title` | Chùa Thiên Hưng - Gia Lai \| Deep Culture | ティエンフン寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Thiên Hưng - Gia Lai \| Deep Culture | 티엔흥 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
