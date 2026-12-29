# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lam-dong/nha-tho-giao-xu-da-loc`

- **Route:** `/van-hoa/lam-dong/nha-tho-giao-xu-da-loc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lam-dong/nha-tho-giao-xu-da-loc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lam-dong__nha-tho-giao-xu-da-loc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lam-dong/nha-tho-giao-xu-da-loc | 🟠 HIGH | 2 | 2 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟠 HIGH | `blocks[16]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | Nhầm 'Dinh' (dinh thự/cung điện) thành 'Đình' (Casa comunal). | Sửa thành 'Palacio I Bảo Đại'. |
| `es` | 🟠 HIGH | `headings[7]` | Dinh I Bảo Đại | Casa comunal I Bảo Đại | `mistranslation` | Nhầm 'Dinh' (dinh thự/cung điện) thành 'Đình' (nhà công cộng/đình làng - Casa comunal). | Sửa thành 'Palacio I Bảo Đại'. |
| `zh` | 🟠 HIGH | `blocks[4]` | Tọa lạc tại khu vực Túy Sơn, trên tuyến đường từ Đà Lạt đi Đơn Dương, Nhà thờ Giáo xứ Đa Lộc | 多禄堂区教堂坐落于绥山地区，位于从大叻前往多农的路线上 | `wrong_place_name` | Dịch nhầm huyện Đơn Dương (Lâm Đồng) thành 多农 (Đắk Nông). | Sửa 多农 thành 单阳 (Đơn Dương). |
| `zh` | 🟠 HIGH | `description` | Nằm trên cung đường từ Đà Lạt đi Đơn Dương, Nhà thờ Đa Lộc mang vẻ đẹp giản dị, thanh bình | 多禄教堂位于从大叻前往多农的路上，在高原景观中展现出朴素、宁静之美。 | `wrong_place_name` | Dịch nhầm huyện Đơn Dương (Lâm Đồng) thành 多农 (tỉnh Đắk Nông). | Sửa 多农 thành 单阳 (Đơn Dương). |
