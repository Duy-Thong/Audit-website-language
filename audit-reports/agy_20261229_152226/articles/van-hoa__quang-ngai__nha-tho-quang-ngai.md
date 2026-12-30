# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/nha-tho-quang-ngai`

- **Route:** `/van-hoa/quang-ngai/nha-tho-quang-ngai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/nha-tho-quang-ngai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__nha-tho-quang-ngai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/nha-tho-quang-ngai | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `description, headings[4], blocks[5], blocks[9]` | kiến trúc Roman | römischen Baustil / Römische Architektur / römischen Stil | `mistranslation` | 'Römisch' nghĩa là La Mã cổ đại, trong khi 'kiến trúc Roman' (Romanesque) trong tiếng Đức phải là 'romanisch'. | Đổi 'römisch-' thành 'romanisch-' (ví dụ: 'romanischen Baustil', 'Romanische Architektur'). |
| `en` | 🟡 MEDIUM | `description, headings[4], blocks[5], blocks[9]` | kiến trúc Roman | Roman architectural style / Roman architecture / Roman style | `mistranslation` | 'Kiến trúc Roman' trong tiếng Việt (từ tiếng Pháp 'roman') chỉ kiến trúc Romanesque (Trung cổ), không phải kiến trúc La Mã cổ đại (Roman). | Đổi 'Roman' thành 'Romanesque' trong các ngữ cảnh chỉ phong cách kiến trúc. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật '寺' ở mục Địa điểm gần đây. | Phiên âm sang katakana: 'バオリン寺'. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Bảo Linh | Bảo Linh 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với tiếng Hàn '사찰' ở mục Địa điểm gần đây. | Phiên âm sang tiếng Hàn: '바오린 사찰'. |
| `zh` | 🟡 MEDIUM | `description, headings[4], blocks[5], blocks[9]` | kiến trúc Roman | 罗马式建筑风格 / 罗马式建筑 / 罗马式风格 | `mistranslation` | '罗马式' chỉ kiến trúc La Mã cổ đại (Roman), còn 'kiến trúc Roman' (Romanesque) trong tiếng Trung là '罗曼式'. | Đổi '罗马式' thành '罗曼式'. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[15]` | Chùa Bảo Linh | Bảo Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán '寺' ở mục Địa điểm gần đây. | Dịch sang chữ Hán: '宝灵寺'. |
