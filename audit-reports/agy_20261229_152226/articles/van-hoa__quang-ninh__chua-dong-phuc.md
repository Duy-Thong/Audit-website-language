# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-dong-phuc`

- **Route:** `/van-hoa/quang-ninh/chua-dong-phuc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-dong-phuc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-dong-phuc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-dong-phuc | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-dong-phuc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-dong-phuc | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[11]` | có cây thị gần 900 năm tuổi | include a nearly 900-year-old star apple tree | `mistranslation` | 'cây thị' (Diospyros decandra) bị dịch nhầm thành 'star apple tree' (cây vú sữa). | include a nearly 900-year-old Diospyros decandra (thi) tree |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Đình Yên Giang | Yên Giang亭 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với chữ Hán '亭'. | イエンザン亭 |
| `ja` | 🟡 MEDIUM | `headings[7]` | Đình Yên Giang | Yên Giang亭 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với chữ Hán '亭'. | イエンザン亭 |
| `ko` | 🟡 MEDIUM | `blocks[11]` | có cây thị gần 900 năm tuổi | 경내에는 약 900년 된 씨나무와 | `mistranslation` | 'cây thị' bị dịch sai thành '씨나무' (cây hạt giống). | 티(thị) 나무 |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Đình Yên Giang | Yên Giang 정자 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với tiếng Hàn '정자'. | 옌장 정 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Hưng Đạo Đại Vương Trần Quốc Tuấn | 흥도아 대왕 쩐 꾸옥 뚜언 | `person_name_typo` | Danh hiệu 'Hưng Đạo' bị viết sai thành '흥도아' (Hưng Đoa) thay vì '흥다오'. | 흥다오 대왕 쩐 꾸옥 뚜언 |
| `ko` | 🟡 MEDIUM | `headings[7]` | Đình Yên Giang | Yên Giang 정자 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với tiếng Hàn '정자'. | 옌장 정 |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Đình Yên Giang | Yên Giang古亭 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với chữ Hán '古亭'. | 安江亭 |
| `zh` | 🟡 MEDIUM | `headings[7]` | Đình Yên Giang | Yên Giang古亭 | `mixed_script` | Sót tiếng Việt có dấu 'Yên Giang' ghép với chữ Hán '古亭'. | 安江亭 |
| `es` | 🔵 LOW | `blocks[10]` | bậc thềm, hành lang bằng đá xanh | las escaleras y el corredor de piedra verde | `mistranslation` | 'đá xanh' (bluestone) bị dịch theo nghĩa đen là 'piedra verde' (đá màu xanh lá). | las escaleras y el corredor de piedra azul |
| `ko` | 🔵 LOW | `description` | Chùa Đống Phúc nằm sát bến Rừng | 동푹사는 바익당강 좌안 삼거리, 럼선착장 인근에 위치하며 | `place_name_error` | 'bến Rừng' bị phiên âm nhầm thành '럼선착장' (bến Lâm). | 렁 선착장 |
