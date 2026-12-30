# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-mau-thuong`

- **Route:** `/van-hoa/lao-cai/den-mau-thuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-mau-thuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-mau-thuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-mau-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-mau-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-mau-thuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-mau-thuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-mau-thuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟡 MEDIUM | `blocks[10]` | lễ dâng hương, tế lễ, hầu đồng và thực hành tín ngưỡng | 献香、祭祀、童託（ホンダオ）など、母神三府信仰の儀礼 | `WRONG_TERM` | Thuật ngữ văn hóa 'hầu đồng' bị phiên âm sai trong ngoặc thành 'ホンダオ' (âm giống 'hồn đạo'). | 献香、祭祀、童託（ハウドン）など、母神三府信仰の儀礼 |
| `zh` | 🟡 MEDIUM | `blocks[8]` | Đền thờ Thánh Mẫu Liễu Hạnh | 祠庙供奉圣母女柳杏 | `WRONG_NAME` | Thừa chữ '女' trong tên '圣母女柳杏', cách viết chuẩn tiếng Trung là '圣母柳杏'. | 祠庙供奉圣母柳杏 |
