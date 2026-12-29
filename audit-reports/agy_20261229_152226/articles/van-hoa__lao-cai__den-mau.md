# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/den-mau`

- **Route:** `/van-hoa/lao-cai/den-mau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/den-mau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__den-mau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/den-mau | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/den-mau | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/den-mau | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟡 MEDIUM | `blocks[11]` | nổi bật là lễ vía ngày 27 tháng Hai | 突出的是农历二月二十七日的忌日礼 | `WRONG_TERM` | 'lễ vía' (ngày sinh/ngày hiển linh/lễ kỷ niệm) bị dịch thành '忌日礼' (lễ giỗ/ngày mất), sai sắc thái thuật ngữ tín ngưỡng. | 突出的是农历二月二十七日的诞辰礼 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | thờ Thánh Mẫu Liễu Hạnh | 供奉圣母女柳杏 | `WRONG_NAME` | Thừa chữ '女' trong tên '圣母女柳杏' (lặp lại ở blocks[7] và blocks[10]), cách viết chuẩn là '圣母柳杏'. | 供奉圣母柳杏 |
| `ja` | 🔵 LOW | `headings[7]` | Chùa Tân Bảo | Tân Bảo寺 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán Nhật ('Tân Bảo寺', tương tự ở headings[8..9] và blocks[14..16]). | タンバオ寺 |
| `zh` | 🔵 LOW | `headings[7]` | Chùa Tân Bảo | Tân Bảo寺 | `MIXED_SCRIPT` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ('Tân Bảo寺', tương tự ở headings[8..9] và blocks[14..16]). | 新宝寺 |
