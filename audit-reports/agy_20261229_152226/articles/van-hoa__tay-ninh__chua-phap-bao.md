# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tay-ninh/chua-phap-bao`

- **Route:** `/van-hoa/tay-ninh/chua-phap-bao`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tay-ninh/chua-phap-bao
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tay-ninh__chua-phap-bao.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tay-ninh/chua-phap-bao | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tay-ninh/chua-phap-bao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tay-ninh/chua-phap-bao | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tay-ninh/chua-phap-bao | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tay-ninh/chua-phap-bao | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tay-ninh/chua-phap-bao | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tay-ninh/chua-phap-bao | 🔵 LOW | 2 | 0 | 0 | 2 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[14], blocks[18]` | Tòa Thánh Tây Ninh | 떠이닌 성당 | `mistranslation_cultural_term` | Dịch sai 'Tòa Thánh Tây Ninh' (đạo Cao Đài) thành '떠이닌 성당' (nhà thờ Công giáo). | 떠이닌 성좌 |
| `ja` | 🟡 MEDIUM | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Cẩm Phong寺 / Hiệp Long寺 / Bảo Pháp寺 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' trong phần địa điểm gần đây. | カムフォン寺 / ヒエップロン寺 / バオファップ寺 |
| `ko` | 🟡 MEDIUM | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Cẩm Phong 사찰 / Hiệp Long 사찰 / Bảo Pháp 사찰 | `mixed_script` | Sót tiếng Việt có dấu ghép với '사찰' trong phần địa điểm gần đây. | 껌퐁 사찰 / 히엡롱 사찰 / 바오팝 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Cẩm Phong寺 / Hiệp Long寺 / Bảo Pháp寺 | `mixed_script` | Sót tiếng Việt có dấu ghép với chữ Hán '寺' trong phần địa điểm gần đây. | 锦峰寺 / 协隆寺 / 宝法寺 |
| `de` | 🔵 LOW | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Cẩm Phong / Pagode Hiệp Long / Pagode Bảo Pháp |
| `es` | 🔵 LOW | `headings[14], blocks[18]` | Tòa Thánh Tây Ninh | Tòa Thánh Tây Ninh | `untranslated_term` | Giữ nguyên hoàn toàn cụm 'Tòa Thánh Tây Ninh' chưa dịch sang tiếng Tây Ban Nha. | Santa Sede de Tây Ninh |
| `es` | 🔵 LOW | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagoda'. | Pagoda Cẩm Phong / Pagoda Hiệp Long / Pagoda Bảo Pháp |
| `fr` | 🔵 LOW | `headings[7..9], blocks[11..13]` | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | Chùa Cẩm Phong / Chùa Hiệp Long / Chùa Bảo Pháp | `untranslated_term` | Giữ nguyên 'Chùa' tiếng Việt trong khi các chùa khác dịch thành 'Pagode'. | Pagode Cẩm Phong / Pagode Hiệp Long / Pagode Bảo Pháp |
