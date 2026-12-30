# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ninh/chua-chanh`

- **Route:** `/van-hoa/quang-ninh/chua-chanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ninh/chua-chanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ninh__chua-chanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ninh/chua-chanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ninh/chua-chanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ninh/chua-chanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ninh/chua-chanh | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ninh/chua-chanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ninh/chua-chanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ninh/chua-chanh | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[5]` | trong đó cây gạo nở hoa đỏ vào tháng ba | 3월에 붉은 꽃을 피우는 자엽목 면화나무를 포함한 고목들로 | `mistranslation_and_addition` | Thêm từ '자엽목' không có trong bản gốc và dịch 'cây gạo' thành '면화나무' (cây bông vải) thay vì '목면나무'. | 3월에 붉은 꽃을 피우는 목면나무 |
| `ko` | 🟡 MEDIUM | `description` | xã Quỳnh Lâu, tổng Hà Bắc, huyện Yên Hưng, phủ Sơn Định trước đây... | 꽝라우 사, 하박 총, 옌흥 현, 선딘 부에 속했다가... | `place_name_error` | Tên xã 'Quỳnh Lâu' bị phiên âm sai thành '꽝라우' (Quang Lâu). | 꾸인러우 사 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | hồ bán nguyệt rộng hơn một sào | 庭院中面积超过一亩的半月湖 | `unit_mistranslation` | Đơn vị 'một sào' (360 m²) bị dịch thành '一亩' (1 mẫu = 10 sào). | 面积超过一高（约360平方米）的半月湖 |
| `zh` | 🟡 MEDIUM | `description` | huyện Yên Hưng, phủ Sơn Định trước đây... | 先安兴县，山定府，后为共和社。 | `place_name_error` | Tên huyện 'Yên Hưng' bị dịch thừa chữ '先' thành '先安兴县'. | 安兴县 |
| `es` | 🔵 LOW | `blocks[10]` | bờ hồ xây bằng đá xanh | con orillas construidas en piedra verde | `mistranslation` | 'đá xanh' (bluestone) bị dịch theo nghĩa đen là 'piedra verde' (đá màu xanh lá). | con orillas construidas en piedra azul |
