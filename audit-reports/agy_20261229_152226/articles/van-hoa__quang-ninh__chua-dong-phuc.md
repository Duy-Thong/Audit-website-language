# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-dong-phuc`

- **Route:** `/van-hoa/quang-ninh/chua-dong-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-dong-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-dong-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-dong-phuc | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[11]` | có cây thị gần 900 năm tuổi | include a nearly 900-year-old star apple tree | `mistranslation` | 'cây thị' (Diospyros decandra) bị dịch nhầm thành 'star apple tree' (cây vú sữa). | include a nearly 900-year-old Diospyros decandra (thi) tree |
| `ko` | 🟡 MEDIUM | `blocks[11]` | có cây thị gần 900 năm tuổi | 경내에는 약 900년 된 씨나무와 | `mistranslation` | 'cây thị' bị dịch sai thành '씨나무' (cây hạt giống). | 티(thị) 나무 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Hưng Đạo Đại Vương Trần Quốc Tuấn | 흥도아 대왕 쩐 꾸옥 뚜언 | `person_name_typo` | Danh hiệu 'Hưng Đạo' bị viết sai thành '흥도아' (Hưng Đoa) thay vì '흥다오'. | 흥다오 대왕 쩐 꾸옥 뚜언 |
| `es` | 🔵 LOW | `blocks[10]` | bậc thềm, hành lang bằng đá xanh | las escaleras y el corredor de piedra verde | `mistranslation` | 'đá xanh' (bluestone) bị dịch theo nghĩa đen là 'piedra verde' (đá màu xanh lá). | las escaleras y el corredor de piedra azul |
