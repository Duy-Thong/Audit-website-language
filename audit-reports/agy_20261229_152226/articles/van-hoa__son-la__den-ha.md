# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/den-ha`

- **Route:** `/van-hoa/son-la/den-ha`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/den-ha
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__den-ha.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/den-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/den-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/den-ha | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/den-ha | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/den-ha | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[7]` | nữ tướng được cộng đồng người Thái tôn kính | la generala venerada por la comunidad tailandesa | `cultural_term` | Dịch sai tộc người: 'cộng đồng người Thái' (dân tộc Thái ở Việt Nam) bị dịch thành 'comunidad tailandesa' (người Thái Lan). | Sửa 'comunidad tailandesa' thành 'comunidad thai'. |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han祠 | `mixed_script` | Trộn tiếng Việt có dấu (Nàng Han) với chữ Hán/Nhật (祠) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「ナンハン祠」 hoặc 「ナンハン廟」. |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han 사당 | `mixed_script` | Trộn tiếng Việt có dấu (Nàng Han) với tiếng Hàn (사당) ở phần Địa điểm gần đây. | Đổi sang tiếng Hàn nhất quán như 「낭한 사당」. |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[6], blocks[7]` | Đền Linh Sơn Thủy Từ | 灵山寺祠 | `wrong_place_name` | Dịch sai tên Hán-Việt: 'Linh Sơn Thủy Từ' (Thủy Từ = 水祠) bị dịch thành '灵山寺祠' (mất chữ 水 và thêm 寺). | Sửa 「灵山寺祠」 thành 「灵山水祠」. |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Đền Nàng Han | Nàng Han庙 | `mixed_script` | Trộn tiếng Việt có dấu (Nàng Han) với chữ Hán (庙) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「娘寒庙」 hoặc 「娘寒祠」. |
