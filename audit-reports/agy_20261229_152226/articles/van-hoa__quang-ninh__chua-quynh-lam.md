# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-quynh-lam`

- **Route:** `/van-hoa/quang-ninh/chua-quynh-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-quynh-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-quynh-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-quynh-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-quynh-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-quynh-lam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-quynh-lam | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-quynh-lam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-quynh-lam | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-quynh-lam | 🟠 HIGH | 2 | 1 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[10]` | Lưu Ly Phật điện phía sau | die Vairocana-Halle hinten | `wrong_cultural_term` | Dịch sai tên "Lưu Ly Phật điện" thành "Vairocana-Halle" (Tỳ Lô Giá Na). | die Lưu-Ly-Halle hinten |
| `es` | 🟠 HIGH | `blocks[10]` | Lưu Ly Phật điện phía sau | la sala de Buda Vairocana detrás | `wrong_cultural_term` | Dịch sai tên "Lưu Ly Phật điện" thành "Buda Vairocana" (Tỳ Lô Giá Na). | la sala de Buda Lưu Ly detrás |
| `fr` | 🟠 HIGH | `blocks[10]` | Lưu Ly Phật điện phía sau | le sanctuaire de Vairocana à l'arrière | `wrong_cultural_term` | Dịch sai tên "Lưu Ly Phật điện" (điện Phật Dược Sư/Lưu Ly) thành "Vairocana" (Tỳ Lô Giá Na). | le sanctuaire de Lưu Ly (Bouddha de la Médecine) à l'arrière |
| `es` | 🟡 MEDIUM | `blocks[11]` | hai cột gỗ ngọc am | dos columnas de madera de jade | `wrong_cultural_term` | Dịch sai tên loại gỗ quý "gỗ ngọc am" thành "madera de jade" (gỗ ngọc bích). | dos columnas de madera de ngọc am |
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[13..14]` | Đền An Sinh / Chùa Trung Tiết | An Sinh祠 / Trung Tiết寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Nhật. | アンシン祠 / チュンティエット寺 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | bằng ngọc thạch | 석고 옥 석가모니불상 | `mistranslation` | Dịch nhầm "ngọc thạch" thành "석고 옥" (thạch cao + ngọc). | 백옥 석가모니불상 |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[13..14]` | Đền An Sinh / Chùa Trung Tiết | An Sinh 사당 / Trung Tiết 사찰 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hangul trong bản tiếng Hàn. | 안신 사당 / 쭝티엣 사찰 |
| `zh` | 🟡 MEDIUM | `headings[7..8], blocks[13..14]` | Đền An Sinh / Chùa Trung Tiết | An Sinh庙 / Trung Tiết寺 | `mixed_script` | Phần Địa điểm gần đây trộn tiếng Việt có dấu với chữ Hán trong bản tiếng Trung. | 安生庙 / 中节寺 |
