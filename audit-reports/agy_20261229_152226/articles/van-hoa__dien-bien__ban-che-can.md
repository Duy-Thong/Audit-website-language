# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-che-can`

- **Route:** `/van-hoa/dien-bien/ban-che-can`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-che-can
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-che-can.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-che-can | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-che-can | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-che-can | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-che-can | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[7]` | Các ngôi nhà sàn tại bản Che Căn mang đậm kiến trúc người Thái Đen với phần mái lợp khau cút đặc trưng | 班车根村的干栏式房屋带有浓厚的黑泰人建筑风格，拥有独特的“考古”草屋顶 | `mistranslation_cultural_term` | 'khau cút' (biểu tượng trang trí nóc mái nhà Thái Đen) bị dịch sai nghĩa hoàn toàn thành '“考古”草屋顶' (mái cỏ 'khảo cổ'). | Sửa thành '独特的“考库”（khau cút）屋顶装饰'. |
| `ja` | 🔵 LOW | `title` | Bản Che Căn - Điện Biên \| Deep Culture | バン・チェ・カン - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bản Che Căn - Điện Biên \| Deep Culture | 반 체 껀 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
