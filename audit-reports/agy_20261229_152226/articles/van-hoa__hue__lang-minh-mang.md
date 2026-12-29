# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/lang-minh-mang`

- **Route:** `/van-hoa/hue/lang-minh-mang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/lang-minh-mang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__lang-minh-mang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/lang-minh-mang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/lang-minh-mang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/lang-minh-mang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/lang-minh-mang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/lang-minh-mang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/lang-minh-mang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/lang-minh-mang | 🟡 MEDIUM | 3 | 0 | 3 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[6], blocks[7]` | Từ Đại Hồng Môn ở phía trước... Mở đầu hành trình là Đại Hồng Môn | 从前方的太红门... 行程的起点是太红门 | `proper_noun_error` | Dịch sai tên cổng 'Đại Hồng Môn' (大红门) thành '太红门' (Thái Hồng Môn) 3 lần trong blocks[6] và blocks[7]. | 大红门 |
| `es` | 🟡 MEDIUM | `blocks[12]` | Những mái ngói lưu ly, cấu kiện gỗ | Los techos de tejas lưu ly, los elementos de madera | `leftover_vietnamese` | Sót từ tiếng Việt 'lưu ly' chưa dịch trong câu tiếng Tây Ban Nha. | Los techos de tejas vidriadas (lưu ly) |
| `es` | 🟡 MEDIUM | `blocks[6]` | nối tiếp nhau qua sân chầu, nhà bia, tẩm điện | se suceden a través del patio chầu, la casa de la estela, el tẩm điện | `leftover_vietnamese` | Sót từ tiếng Việt có dấu 'chầu' và 'tẩm điện' giữa câu tiếng Tây Ban Nha. | el patio de audiencias, el pabellón de la estela, la zona de templos |
| `es` | 🟡 MEDIUM | `blocks[8]` | Qua khu tẩm điện là điện Sùng Ân | Pasando el área del tẩm điện está el điện Sùng Ân | `leftover_vietnamese` | Sót từ tiếng Việt 'tẩm điện' và 'điện' trong câu tiếng Tây Ban Nha. | Pasando el área de templos está el Palacio Sùng Ân |
| `ko` | 🟡 MEDIUM | `blocks[6]` | các lớp không gian nối tiếp nhau qua sân chầu, nhà bia, tẩm điện | 여러 공간 층이 사죠(뜰), 비정, 침전, 호수 | `mistranslation` | Phiên âm sai/khó hiểu 'sân chầu' thành '사죠(뜰)'. | 여러 공간 층이 조정 뜰(또는 배정), 비정, 침전 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | nơi đặt bia Thánh Đức Thần Công | 지은 비인 탄득턴꽁 비석이 있는 비정이 나온다. | `grammar_error` | Thừa/sai từ '비인' trước tên bia và phiên âm thiếu '타인득턴꽁' (viết thành '탄득턴꽁'). | 지은 타인득턴꽁(성덕신공) 비석이 있는 비정이 나온다. |
| `ja` | 🔵 LOW | `blocks[4], blocks[15]` | Nằm trên vùng núi Cẩm Khê... rất riêng của Huế. | 「カムケー山脈...美しさが依然として存在しているのです。」 | `formatting_artifact` | Toàn bộ thân bài tiếng Nhật bị bọc trong cặp dấu ngoặc kép thừa 「...」 ở blocks[4] và blocks[15]. | Xóa dấu 「 ở đầu blocks[4] và dấu 」 ở cuối blocks[15]. |
