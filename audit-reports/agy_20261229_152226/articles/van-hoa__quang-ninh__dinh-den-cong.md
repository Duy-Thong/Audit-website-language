# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/dinh-den-cong`

- **Route:** `/van-hoa/quang-ninh/dinh-den-cong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/dinh-den-cong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__dinh-den-cong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/dinh-den-cong | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/dinh-den-cong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/dinh-den-cong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/dinh-den-cong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/dinh-den-cong | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/dinh-den-cong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/dinh-den-cong | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `headings[2], blocks[4], blocks[5], blocks[7], blocks[8], blocks[9], blocks[11]` | Hưng Đạo Đại Vương / Trần Hưng Đạo | 흥도아이 대왕 / 쩐 흥도아이 | `wrong_name` | Phiên âm sai tên nhân vật lịch sử 'Hưng Đạo' thành '흥도아이' (đọc nhầm Đạo thành Đoái). | 흥다오 대왕 / 쩐 흥다오 |
| `fr` | 🟡 MEDIUM | `blocks[13]` | Lễ hội Đình Đền Công | La fête du Maison communale Đền Công | `grammar` | Sai giống danh từ tiếng Pháp: 'Maison' là giống cái, không thể dùng 'du' (giống đực). | La fête de la Maison communale Đền Công |
| `ja` | 🟡 MEDIUM | `headings[7..8], blocks[16..17]` | Chùa Đống Phúc / Đình Yên Giang | Đống Phúc寺 / Yên Giang亭 | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán trong mục Địa điểm gần đây. | ドンフック寺 / イエンザン亭 |
| `ko` | 🟡 MEDIUM | `headings[4], blocks[10], blocks[11]` | gỗ lim | 자단나무 | `mistranslation` | Dịch sai 'gỗ lim' (gỗ thiết mộc/ironwood) thành '자단나무' (gỗ tử đàn/trắc). | 철목 (림 나무) |
| `ko` | 🟡 MEDIUM | `headings[7..8], blocks[16..17]` | Chùa Đống Phúc / Đình Yên Giang | Đống Phúc 사찰 / Yên Giang 정자 | `mixed_script` | Sót tên tiếng Việt có dấu trong mục Địa điểm gần đây. | 동푹 사찰 / 옌장 정자 |
| `zh` | 🟡 MEDIUM | `headings[7..8], blocks[16..17]` | Chùa Đống Phúc / Đình Yên Giang | Đống Phúc寺 / Yên Giang古亭 | `mixed_script` | Sót tên tiếng Việt có dấu ghép với chữ Hán trong mục Địa điểm gần đây. | 同福寺 / 安江亭 |
| `de` | 🔵 LOW | `blocks[13]` | Lễ hội Đình Đền Công | Das Fest des Đền Công-Gemeinschaftshaus | `grammar` | Thiếu đuôi sở hữu cách (Genitiv '-es') sau mạo từ 'des'. | Das Fest des Đền Công-Gemeinschaftshauses |
