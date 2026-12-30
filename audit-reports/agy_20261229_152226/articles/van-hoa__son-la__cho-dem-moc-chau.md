# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/cho-dem-moc-chau`

- **Route:** `/van-hoa/son-la/cho-dem-moc-chau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/cho-dem-moc-chau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__cho-dem-moc-chau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/cho-dem-moc-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/cho-dem-moc-chau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/cho-dem-moc-chau | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/cho-dem-moc-chau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/cho-dem-moc-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/cho-dem-moc-chau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/cho-dem-moc-chau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[5]` | Nằm tại phường Thảo Nguyên, tỉnh Sơn La | 선라성 타이응우옌방에 위치한 | `wrong_place_name` | Dịch sai tên địa danh: 'phường Thảo Nguyên' bị dịch thành '타이응우옌방' (phường Thái Nguyên). | Sửa '타이응우옌방' thành '타오응우옌방'. |
| `ja` | 🟡 MEDIUM | `headings[11], blocks[18]` | Hang Dơi | Dơi洞窟 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với chữ Hán/Nhật (洞窟) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「ゾイ洞窟」 hoặc 「コウモリ洞窟」. |
| `ja` | 🟡 MEDIUM | `headings[12], blocks[19]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Trộn tiếng Việt có dấu (Phượng Hoàng) với chữ Hán/Nhật (寺) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「フオンホアン寺」 hoặc 「鳳凰寺」. |
| `ko` | 🟡 MEDIUM | `headings[11], blocks[18]` | Hang Dơi | Dơi 동굴 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với tiếng Hàn (동굴) ở phần Địa điểm gần đây. | Đổi sang tiếng Hàn nhất quán như 「조이 동굴」 hoặc 「박쥐 동굴」. |
| `ko` | 🟡 MEDIUM | `headings[12], blocks[19]` | Chùa Phượng Hoàng | Phượng Hoàng 사찰 | `mixed_script` | Trộn tiếng Việt có dấu (Phượng Hoàng) với tiếng Hàn (사찰) ở phần Địa điểm gần đây. | Đổi sang tiếng Hàn nhất quán như 「프엉호앙 사원」. |
| `zh` | 🟡 MEDIUM | `headings[11], blocks[18]` | Hang Dơi | Dơi洞 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với chữ Hán (洞) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「蝙蝠洞」. |
| `zh` | 🟡 MEDIUM | `headings[12], blocks[19]` | Chùa Phượng Hoàng | Phượng Hoàng寺 | `mixed_script` | Trộn tiếng Việt có dấu (Phượng Hoàng) với chữ Hán (寺) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「凤凰寺」. |
