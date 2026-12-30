# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/bao-tang-son-la`

- **Route:** `/van-hoa/son-la/bao-tang-son-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/bao-tang-son-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__bao-tang-son-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/bao-tang-son-la | 🔵 LOW | 1 | 0 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/bao-tang-son-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[9]` | đặc biệt là sách chữ Thái cổ và sách cổ của người Dao. | especialmente libros en escritura tailandesa antigua y libros antiguos del pueblo Dao. | `cultural_term` | Dịch sai tộc người: 'chữ Thái cổ' (dân tộc Thái ở Việt Nam) bị dịch thành 'escritura tailandesa' (tiếng Thái Lan). | Sửa 'tailandesa' thành 'thai' ('escritura thai antigua'). |
| `zh` | 🔵 LOW | `blocks[5], blocks[10]` | trên đồi Khau Cả | Khau Cả山丘上 | `mixed_script` | Trộn tên tiếng Việt có dấu (Khau Cả) trực tiếp với chữ Hán (山丘). | Dùng phiên âm Hán Việt hoặc bỏ dấu như 「考卡山丘」 hoặc 「考卡（Khau Cả）山丘」. |
