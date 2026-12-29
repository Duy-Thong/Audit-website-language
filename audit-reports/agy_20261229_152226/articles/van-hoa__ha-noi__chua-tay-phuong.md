# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/chua-tay-phuong`

- **Route:** `/van-hoa/ha-noi/chua-tay-phuong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/chua-tay-phuong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__chua-tay-phuong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/chua-tay-phuong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/chua-tay-phuong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[6]` | Ngoài ra, chùa còn lưu giữ... | 此外, 사원에는 여러 시대에 걸친... | `mixed_script` | Chinese characters 此外 leaked into Korean text. **→ Gợi ý:** Replace 此外 with 또한 or 이 밖에도. |
