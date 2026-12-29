# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-tinh/chua-am-dien-quang-tu`

- **Route:** `/van-hoa/ha-tinh/chua-am-dien-quang-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-tinh/chua-am-dien-quang-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-tinh__chua-am-dien-quang-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟠 HIGH | 5 | 2 | 3 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟠 HIGH | 6 | 2 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-tinh/chua-am-dien-quang-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `description` | Chùa Am, tên chữ Diên Quang Tự... (thế kỷ XV) | 多くの歴史資料によると、寺は世紀初頭頃に建てられました... | `omission` | Bị sót số thế kỷ '15' trong cụm '世紀初頭頃に' (chỉ ghi 'đầu thế kỷ'). | Bổ sung số 15 thành '15世紀初頭頃に'. |
| `ja` | 🟠 HIGH | `headings[3], blocks[5], blocks[6], blocks[7], blocks[8], blocks[11]` | Hoàng hậu Bạch Ngọc | 白玉石皇后 | `wrong_person_name` | Dịch sai danh xưng 'Hoàng hậu Bạch Ngọc' thành '白玉石皇后' (thêm chữ '石' - đá). | Đổi thành '白玉皇后'. |
| `zh` | 🟠 HIGH | `description` | Chùa Am, tên chữ Diên Quang Tự... (thế kỷ XV) | 据多种史料记载，该寺建于大约世纪初…… | `omission` | Bị sót số thế kỷ '15' trong cụm '大约世纪初'. | Bổ sung số 15 thành '大约15世纪初'. |
| `zh` | 🟠 HIGH | `headings[14], blocks[22]` | Chùa Hang | 香寺 | `wrong_proper_name` | Dịch nhầm 'Chùa Hang' thành '香寺' (Chùa Hương). | Đổi thành '洞寺' hoặc '岩寺'. |
| `en` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi Temple' \| Chuẩn H1='Cho Cui Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[17]` | Chùa Phong Phạn | Phong Phạn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi祠 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi祠) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi祠' \| Chuẩn H1='チョークイ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[10]` | với khoảng 60 cột gỗ mít | 약 60개의 미티 나무 기둥 | `mistranslation` | Chuyển âm từ tiếng Việt 'mít' thành '미티' không có nghĩa trong tiếng Hàn. | Dịch thành '잭프루트 나무 기둥' hoặc '바라밀 나무 기둥'. |
| `ko` | 🟡 MEDIUM | `blocks[17]` | Chùa Phong Phạn | Phong Phạn 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi 사당 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi 사당 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi 사당' \| Chuẩn H1='쩌꾸이 사당' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[23]` | Chùa Hang | 추아 항 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='추아 항' \| Chuẩn H1='축항 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[17]` | Chùa Phong Phạn | Phong Phạn寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phạn寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Đền Cả - Dinh Đô Quan Hoàng Mười | 大庙-黄十官祠 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Cả - Dinh Đô Quan Hoàng Mười' \| Thực tế='大庙-黄十官祠' \| Chuẩn H1='大庙 - 十皇爷都城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi庙 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Chợ, Củi庙) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đền Chợ Củi | Chợ Củi庙 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Chợ Củi' \| Thực tế='Chợ Củi庙' \| Chuẩn H1='集市柴祠' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Chùa Am - Diên Quang Tự - Hà Tĩnh \| Deep Culture | 암 사원 - 지엔꽝 사 - 하띤 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
