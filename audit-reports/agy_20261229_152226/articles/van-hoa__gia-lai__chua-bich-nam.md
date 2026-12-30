# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/gia-lai/chua-bich-nam`

- **Route:** `/van-hoa/gia-lai/chua-bich-nam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/gia-lai/chua-bich-nam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__gia-lai__chua-bich-nam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/gia-lai/chua-bich-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/gia-lai/chua-bich-nam | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/gia-lai/chua-bich-nam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/gia-lai/chua-bich-nam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟡 MEDIUM | `blocks[14]` | ngôi chùa là một điểm dừng chân để tìm hiểu thêm về đời sống Phật giáo | 이 사원은 불교 생활과 지역의 문화 경관을 더 알아볼 수 있는 들러리입니다. | `mistranslation` | Dịch 'điểm dừng chân' thành '들러리' (nghĩa là phù dâu/người làm nền), làm sai lệch hoàn toàn nghĩa câu. | Thay '들러리입니다' bằng '들러볼 만한 곳입니다' hoặc '방문지입니다'. |
| `de` | 🔵 LOW | `blocks[11]` | Các khóa tu niệm Phật từng được tổ chức tại đây | Hier wurden bereitsNianfo-Retreats unter der Anleitung von Hòa thượng Thích Nguyên Huệ abgehalten | `typo` | Thiếu khoảng trắng giữa 'bereits' và 'Nianfo-Retreats'. | Sửa 'bereitsNianfo-Retreats' thành 'bereits Nianfo-Retreats'. |
| `ja` | 🔵 LOW | `title` | Chùa Bích Nam - Gia Lai \| Deep Culture | ビックナム寺 - ザライ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Bích Nam - Gia Lai \| Deep Culture | 빅남 사원 - 자라이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
