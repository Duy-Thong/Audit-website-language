# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh`

- **Route:** `/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__bao-tang-chung-tich-chien-tranh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/bao-tang-chung-tich-chien-tranh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `blocks[7]` | Tiền thân của Bảo tàng Chứng tích Chiến tranh là Nhà Trưng bày tội ác Mỹ - Ngụy. | The predecessor of the War Remnants Museum was the House for Display of American-Ngụy Crimes. | `untranslated_term` | Sót từ tiếng Việt có dấu 'Ngụy' giữa câu tiếng Anh, gây khó hiểu cho người đọc quốc tế. | The predecessor of the War Remnants Museum was the Exhibition House of US and Puppet Regime Crimes. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | số 28 Võ Văn Tần, phường Xuân Hòa, Thành phố Hồ Chí Minh. | 호치민시 쑤언호아동 보반떤街 28번지에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán '街' vào giữa câu tiếng Hàn thay vì dùng từ tiếng Hàn. | 호치민시 쑤언호아동 보반떤 거리 28번지에 위치해 있습니다. |
| `ko` | 🔵 LOW | `title` | Bảo tàng Chứng tích Chiến tranh - Hồ Chí Minh \| Deep Culture | 전쟁 증거 박물관 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
