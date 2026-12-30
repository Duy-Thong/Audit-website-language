# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-hang`

- **Route:** `/van-hoa/an-giang/chua-hang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-hang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-hang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-hang | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-hang | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-hang | 🟠 HIGH | 3 | 1 | 1 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-hang | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-hang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[5]` | tọa lạc trên sườn phía Tây Núi Sam, thuộc phường Vĩnh Tế, tỉnh An Giang. | アンザン省ヴィンテー坊に属するサム山の西側斜面に位置する。 | `unnatural_phrasing` | Lỗi ký tự hỏng mã hóa trong tên phường Vĩnh Tế. | アンザン省ヴィン・テー坊に属する |
| `ko` | 🟠 HIGH | `title` | Chùa Hang - An Giang \| Deep Culture | 축항 사원 - 안장 \| Deep Culture | `mistranslated` | Phiên âm sai tên 'Chùa Hang' thành '축항 사원' (lặp lại ở h1 và nội dung). | 항 사원 - 안장 \| Deep Culture |
| `es` | 🟡 MEDIUM | `blocks[2]` | Chùa Hang | Pagoda Hang | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Hang' \| Thực tế='Pagoda Hang' \| Chuẩn H1='Pagoda de la Cueva' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[10]` | diện mạo của một ngôi cổ tự | d'un pagode ancien | `unnatural_phrasing` | Sai giống ngữ pháp ('pagode' là giống cái: une/la pagode). | d'une pagode ancienne |
| `ko` | 🟡 MEDIUM | `blocks[5]` | thuộc phường Vĩnh Tế, tỉnh An Giang. | 안장성 빈테坊에 속한 삼산 서쪽 기슭에 자리하고 있습니다. | `unnatural_phrasing` | Lẫn chữ Hán '坊' vào văn bản tiếng Hàn. | 안장성 빈테 방에 속한 |
| `zh` | 🟡 MEDIUM | `blocks[5]` | câu chuyện về Ni sư Diệu Thiện, hay Bà Thợ | 这座古寺因妙善尼师（又称“工匠婆”）的故事 | `mistranslated` | Dịch nghĩa đen danh xưng riêng 'Bà Thợ' thành '工匠婆' (bà thợ thủ công). | 又称“婆诗”或“Bà Thợ” |
| `de` | 🔵 LOW | `blocks[11]` | Cùng với Miếu Bà Chúa Xứ Núi Sam | Zusammen mit dem Schrein der Heiligen Mutter des Sam-Berges | `cultural_term_error` | 'Heilige Mutter' mang sắc thái Thánh Mẫu Công giáo. | Schrein der Bà Chúa Xứ des Sam-Berges |
| `ja` | 🔵 LOW | `title` | Chùa Hang - An Giang \| Deep Culture | ハン寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Hang - An Giang \| Deep Culture | 축항 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
