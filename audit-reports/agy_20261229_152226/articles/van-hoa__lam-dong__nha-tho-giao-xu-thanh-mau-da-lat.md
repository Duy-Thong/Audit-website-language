# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat`

- **Route:** `/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__nha-tho-giao-xu-thanh-mau-da-lat.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/nha-tho-giao-xu-thanh-mau-da-lat | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[10]` | đồng thời là điểm dừng chân dành cho du khách yêu thích tìm hiểu kiến trúc và văn hóa Công giáo. | 동시에 가톨릭 건축과 문화를 탐구하기 좋아하는 여행자들을 위한 들러리입니다. | `mistranslation` | '들러리' trong tiếng Hàn nghĩa là phù dâu/phù rể hoặc người làm nền, sai nghĩa hoàn toàn với 'điểm dừng chân'. | Sửa '들러리입니다' thành '들를 만한 곳입니다' hoặc '방문지입니다'. |
| `en` | 🟡 MEDIUM | `blocks[15]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm Cathedral | `wrong_cultural_term` | Nhà thờ giáo xứ bị dịch nhầm thành Cathedral và sót 'Giáo Xứ' chưa dịch. | Sửa thành 'Thien Lam Parish Church'. |
| `en` | 🟡 MEDIUM | `headings[6]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm Cathedral | `wrong_cultural_term` | Nhà thờ giáo xứ (Parish Church) bị dịch nhầm thành Cathedral (Nhà thờ chính tòa) và còn sót 'Giáo Xứ' chưa dịch. | Sửa thành 'Thien Lam Parish Church'. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm大聖堂 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch nhầm thành 大聖堂 (Nhà thờ chính tòa). | Sửa thành 'ティエンラム教区教会'. |
| `ja` | 🟡 MEDIUM | `headings[6]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm大聖堂 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch nhầm thành 大聖堂 (Nhà thờ chính tòa) thay vì 教区教会. | Sửa thành 'ティエンラム教区教会'. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm 대성당 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch nhầm thành 대성당 (Nhà thờ chính tòa). | Sửa thành '티엔럼 본당 성당'. |
| `ko` | 🟡 MEDIUM | `headings[6]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm 대성당 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch nhầm thành 대성당 (Nhà thờ chính tòa). | Sửa thành '티엔럼 본당 성당'. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm大教堂 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch thành 大教堂 thay vì 堂区教堂. | Sửa thành '善林教区教堂'. |
| `zh` | 🟡 MEDIUM | `headings[6]` | Nhà Thờ Giáo Xứ Thiện Lâm | Giáo Xứ Thiện Lâm大教堂 | `wrong_cultural_term` | Sót 'Giáo Xứ' chưa dịch và dịch thành 大教堂 (Nhà thờ lớn/chính tòa) thay vì 堂区教堂. | Sửa thành '善林教区教堂'. |
