# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/nha-tho-long-song`

- **Route:** `/van-hoa/gia-lai/nha-tho-long-song`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/nha-tho-long-song
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__nha-tho-long-song.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/nha-tho-long-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/nha-tho-long-song | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/nha-tho-long-song | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/nha-tho-long-song | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/nha-tho-long-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/nha-tho-long-song | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/nha-tho-long-song | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[5]` | quá trình phát triển của Giáo phận Đông Đàng Trong | 東インドシナ教区の発展過程 | `mistranslation` | 'Đông Đàng Trong' (Đàng Trong / Cochinchina) bị dịch nhầm thành '東インドシナ' (Đông Ấn Độ Chi Na / Đông Dương). | 東コーチシナ教区（または東ダンチョン教区）の発展過程 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | quá trình phát triển của Giáo phận Đông Đàng Trong | 东印度支那教区的发展历程 | `mistranslation` | 'Đông Đàng Trong' (Đàng Trong / Cochinchina) bị dịch nhầm thành '东印度支那' (Đông Ấn Độ Chi Na / Đông Dương). | 东交趾支那教区（或东内路教区）的发展历程 |
| `ja` | 🔵 LOW | `title` | Nhà thờ Lòng Sông - Gia Lai \| Deep Culture | ロンソン教会 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Nhà thờ Lòng Sông - Gia Lai \| Deep Culture | 롱송 성당 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
