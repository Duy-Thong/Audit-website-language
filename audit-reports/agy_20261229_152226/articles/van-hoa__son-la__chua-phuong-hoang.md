# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/chua-phuong-hoang`

- **Route:** `/van-hoa/son-la/chua-phuong-hoang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/chua-phuong-hoang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__chua-phuong-hoang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/chua-phuong-hoang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/chua-phuong-hoang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/chua-phuong-hoang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/chua-phuong-hoang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/chua-phuong-hoang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/chua-phuong-hoang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/chua-phuong-hoang | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi洞窟 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với chữ Hán/Nhật (洞窟) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「ゾイ洞窟」 hoặc 「コウモリ洞窟」. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | giúp nơi đây trở thành một điểm dừng chân khá đặc biệt trong hành trình du lịch Mộc Châu | 이곳을 목쩌우 여행 일정에서 상당히 특별한 들러리로 만들어 주며 | `mistranslation` | Dịch sai nghĩa: 'điểm dừng chân' (stopover) bị dịch thành '들러리' (phù dâu/kẻ làm nền). | Sửa '들러리로' thành '들를 곳으로' hoặc '기착지로'. |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi 동굴 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với tiếng Hàn (동굴) ở phần Địa điểm gần đây. | Đổi sang tiếng Hàn nhất quán như 「조이 동굴」 hoặc 「박쥐 동굴」. |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Hang Dơi | Dơi洞 | `mixed_script` | Trộn tiếng Việt có dấu (Dơi) với chữ Hán (洞) ở phần Địa điểm gần đây. | Dịch thống nhất thành 「蝙蝠洞」. |
