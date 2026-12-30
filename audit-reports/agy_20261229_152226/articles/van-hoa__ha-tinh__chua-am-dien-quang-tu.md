# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-am-dien-quang-tu`

- **Route:** `/van-hoa/ha-tinh/chua-am-dien-quang-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-am-dien-quang-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-am-dien-quang-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Chùa Am, tên chữ Diên Quang Tự... (thế kỷ XV) | 多くの歴史資料によると、寺は世紀初頭頃に建てられました... | `omission` | Bị sót số thế kỷ '15' trong cụm '世紀初頭頃に' (chỉ ghi 'đầu thế kỷ'). | Bổ sung số 15 thành '15世紀初頭頃に'. |
| `ja` | 🟠 HIGH | `headings[3], blocks[5], blocks[6], blocks[7], blocks[8], blocks[11]` | Hoàng hậu Bạch Ngọc | 白玉石皇后 | `wrong_person_name` | Dịch sai danh xưng 'Hoàng hậu Bạch Ngọc' thành '白玉石皇后' (thêm chữ '石' - đá). | Đổi thành '白玉皇后'. |
| `zh` | 🟠 HIGH | `description` | Chùa Am, tên chữ Diên Quang Tự... (thế kỷ XV) | 据多种史料记载，该寺建于大约世纪初…… | `omission` | Bị sót số thế kỷ '15' trong cụm '大约世纪初'. | Bổ sung số 15 thành '大约15世纪初'. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | với khoảng 60 cột gỗ mít | 약 60개의 미티 나무 기둥 | `mistranslation` | Chuyển âm từ tiếng Việt 'mít' thành '미티' không có nghĩa trong tiếng Hàn. | Dịch thành '잭프루트 나무 기둥' hoặc '바라밀 나무 기둥'. |
| `ko` | 🔵 LOW | `title` | Chùa Am - Diên Quang Tự - Hà Tĩnh \| Deep Culture | 암 사원 - 지엔꽝 사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
