# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/thanh-hoa/di-tich-lam-kinh`

- **Route:** `/van-hoa/thanh-hoa/di-tich-lam-kinh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/thanh-hoa/di-tich-lam-kinh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__thanh-hoa__di-tich-lam-kinh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟠 HIGH | 4 | 2 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/thanh-hoa/di-tich-lam-kinh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9], blocks[18]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân Temple | `leftover_vietnamese` | Sót từ tiếng Việt viết thường 'thờ' trong tên địa điểm tiếng Anh. | Tống Duy Tân Temple |
| `ja` | 🟠 HIGH | `headings[9], blocks[18]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân祠 | `character_mixing` | Sót tiếng Việt có dấu và từ 'thờ' viết thường ghép với chữ Hán '祠'. | トン・ズイ・タン廟 |
| `ko` | 🟠 HIGH | `blocks[5], blocks[11]` | thời Lê sơ | 레쩌우 시대 | `wrong_name` | Phiên âm sai 'Lê sơ' thành '레쩌우' (Lê Châu/Lê Trâu). | 레초 시대 |
| `ko` | 🟠 HIGH | `headings[9], blocks[18]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân 사당 | `character_mixing` | Sót tiếng Việt có dấu 'thờ Tống Duy Tân' ghép với tiếng Hàn '사당'. | 똥주이떤 사당 |
| `zh` | 🟠 HIGH | `headings[9], blocks[18]` | Đền thờ Tống Duy Tân | thờ Tống Duy Tân庙 | `character_mixing` | Sót tiếng Việt có dấu 'thờ Tống Duy Tân' ghép với chữ Hán '庙'. | 宋维新祠 |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Nhật. | チャイン寺 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | xã Kiên Thọ | 끼엔토아 | `wrong_name` | Phiên âm sai tên 'xã Kiên Thọ' thành '끼엔토아'. | 끼엔토사 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Tranh | Tranh 사찰 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với tiếng Hàn '사찰'. | 짜인 사찰 |
| `zh` | 🟡 MEDIUM | `blocks[7]` | giành lại độc lập cho Đại Việt | 为Đại Việt（大越）重新赢得独立 | `leftover_vietnamese` | Sót chữ tiếng Việt có dấu 'Đại Việt' trước phần chú thích tiếng Trung. | 为大越重新赢得独立 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[17]` | Chùa Tranh | Tranh寺 | `character_mixing` | Sót chữ Latin 'Tranh' ghép với chữ Hán '寺' trong tiếng Trung. | 争寺 |
