# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/den-tho-tong-duy-tan`

- **Route:** `/van-hoa/thanh-hoa/den-tho-tong-duy-tan`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/den-tho-tong-duy-tan
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__den-tho-tong-duy-tan.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/den-tho-tong-duy-tan | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[7]` | tổ chức cuộc kháng Pháp ở Thanh Hóa | en la organización de la resistencia francesa en Thanh Hóa | `mistranslation` | 'la resistencia francesa' nghĩa là quân kháng chiến của Pháp, sai nghĩa 'cuộc kháng Pháp' (chống Pháp). | en la organización de la resistencia antifrancesa en Thanh Hóa |
| `ja` | 🟡 MEDIUM | `headings[10], blocks[19]` | Đền Bà Triệu | Bà Triệu祠 | `character_mixing` | Sót tiếng Việt có dấu 'Bà Triệu' ghép với chữ Hán '祠' trong tiếng Nhật. | バーチエウ廟 |
| `ja` | 🟡 MEDIUM | `headings[5], blocks[12]` | Địa chỉ đỏ lưu dấu tinh thần yêu nước | 愛国精神の刻印を留める赤い地址 | `mistranslation` | Dùng từ tiếng Trung '地址' (địa chỉ) không tự nhiên trong tiếng Nhật. | 愛国精神の刻印を留める革命の聖地 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Nhật. | チャイン寺 |
| `ko` | 🟡 MEDIUM | `headings[10], blocks[19]` | Đền Bà Triệu | Bà Triệu 사당 | `character_mixing` | Sót tiếng Việt có dấu 'Bà Triệu' ghép với tiếng Hàn '사당'. | 바찌에우 사당 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Tranh | Tranh 사찰 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với tiếng Hàn '사찰'. | 짜인 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[5], blocks[13], blocks[14]` | phường Hạc Thành | 鹤城乡 | `mistranslation` | Dịch sai đơn vị hành chính 'phường' thành '乡' (xã); đúng phải là '坊'. | 鹤城坊 |
| `zh` | 🟡 MEDIUM | `headings[10], blocks[19]` | Đền Bà Triệu | Bà Triệu庙 | `character_mixing` | Sót tiếng Việt có dấu 'Bà Triệu' ghép với chữ Hán '庙' trong tiếng Trung. | 赵妪庙 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[18]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Trung. | 争寺 |
