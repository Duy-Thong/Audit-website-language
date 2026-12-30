# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh`

- **Route:** `/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__nha-tho-giao-xu-dong-vinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/nha-tho-giao-xu-dong-vinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description` | tại Hố Nai, Đồng Nai. (và phường Hố Nai ở blocks[5], [7], [13]) | 位于同奈省新和... (blocks[5], [7], [13]: 新和坊/新和地区) | `wrong_place_name` | Dịch sai địa danh 'Hố Nai' thành '新和' (Tân Hòa) ở description và các đoạn blocks[5], blocks[7], blocks[13]. | Dùng phiên âm '胡奈' hoặc giữ nguyên 'Hố Nai' thay cho '新和'. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | tại ấp Đông Hải 2, phường Hố Nai, tỉnh Đồng Nai. | 동나이성 호나이坊 동하이 2 마을에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '坊' (phường) vào giữa câu tiếng Hàn thay vì viết bằng Hangul. | 동나이성 호나이방 동하이 2 마을에 위치해 있습니다. |
| `ja` | 🔵 LOW | `title` | Nhà thờ Giáo xứ Đông Vinh - Đồng Nai \| Deep Culture | ドンヴィン教区教会 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Nhà thờ Giáo xứ Đông Vinh - Đồng Nai \| Deep Culture | 동빈 본당 성당 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
