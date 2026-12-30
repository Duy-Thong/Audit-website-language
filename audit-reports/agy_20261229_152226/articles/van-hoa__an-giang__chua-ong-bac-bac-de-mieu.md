# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-ong-bac-bac-de-mieu`

- **Route:** `/van-hoa/an-giang/chua-ong-bac-bac-de-mieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-ong-bac-bac-de-mieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-ong-bac-bac-de-mieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-ong-bac-bac-de-mieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 오우 북 사원 (북제묘) - 안장 \| Deep Culture | `mistranslated` | Phiên âm sai tên 'Ông Bắc' thành '오우 북'. | 옹박 사원 (북제묘) - 안장 \| Deep Culture |
| `zh` | 🟠 HIGH | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 北帝庙（关帝庙） - 安江 \| Deep Culture | `cultural_term_error` | Dịch sai Chùa Ông Bắc (Bắc Đế Miếu) thành '关帝庙' (Miếu Quan Công). | 翁北庙（北帝庙） - 安江 \| Deep Culture |
| `fr` | 🟡 MEDIUM | `blocks[6]` | Dấu ấn hội quán của cộng đồng người Hoa | L'empreinte de la maison de commerce de la communauté chinoise | `cultural_term_error` | Dịch 'hội quán' thành 'maison de commerce' (nhà buôn). | L'empreinte de la salle d'assemblée (hội quán) de la communauté chinoise |
| `ja` | 🔵 LOW | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | オンバック寺（北帝廟） - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Ông Bắc (Bắc Đế Miếu) - An Giang \| Deep Culture | 오우 북 사원 (북제묘) - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
