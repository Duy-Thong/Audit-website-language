# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/chua-vinh-trang`

- **Route:** `/van-hoa/dong-thap/chua-vinh-trang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/chua-vinh-trang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__chua-vinh-trang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 3 | 2 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/chua-vinh-trang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/chua-vinh-trang | 🟠 HIGH | 2 | 1 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | featuring the Quốc script style | `mistranslation` | Dịch sai thuật ngữ kiến trúc `kiểu chữ Quốc` (mặt bằng hình chữ 國) thành phong cách chữ viết Quốc ngữ. | Sửa thành `built in the shape of the character "Quốc" (國)`. |
| `es` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | con estilo de escritura Quoc | `mistranslation` | Dịch sai `kiểu chữ Quốc` (kiến trúc hình chữ 國) thành `estilo de escritura Quoc` (phong cách chữ viết). | Sửa thành `con una disposición en forma del carácter «Quốc» (國)`. |
| `fr` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | avec des caractères Quốc... | `mistranslation` | Dịch sai `kiểu chữ Quốc` (kiến trúc hình chữ 國) thành `caractères Quốc` (ký tự chữ Quốc). | Sửa thành `selon un plan en forme du caractère « Quốc » (國)`. |
| `ja` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | 国字のスタイルを持っています | `mistranslation` | Dịch sai `kiểu chữ Quốc` (bố cục hình chữ 國) thành `国字` (chữ Hán do Nhật tạo / quốc tự). | Sửa thành `「國」の字型の伽藍配置を持つ`. |
| `ko` | 🟠 HIGH | `blocks[5]` | phường Mỹ Phong, tỉnh Đồng Tháp | 동탑성 미퐁坊 | `mixed_script` | Chèn chữ Hán (`坊`) trực tiếp vào giữa câu tiếng Hàn thay vì dùng chữ Hangul. | Sửa thành `동탑성 미퐁 방` hoặc `동탑성 미퐁 동`. |
| `ko` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | 꾸옥(Quốc) 서체를 사용합니다 | `mistranslation` | Dịch sai `kiểu chữ Quốc` (bố cục kiến trúc hình chữ 國) thành `서체` (kiểu chữ viết/phông chữ). | Sửa thành `‘國(국)’자 형태의 건축 배치를 갖추고 있습니다`. |
| `zh` | 🟠 HIGH | `description` | mang kiểu chữ Quốc | 带有国语字风格 | `mistranslation` | Dịch sai `kiểu chữ Quốc` (mặt bằng hình chữ 國) thành `国语字` (chữ Quốc ngữ). | Sửa thành `呈“國”字形布局`. |
| `es` | 🔵 LOW | `blocks[10]` | bộ tượng Tam Tôn cổ bằng đồng | el conjunto de estatuas Tam Ton de bronce | `untranslated_term` | Để sót từ tiếng Việt `Tam Ton` không dịch hoặc giải thích trong câu tiếng Tây Ban Nha. | Dịch thành `las estatuas de los Tres Venerables (Tam Tôn)`. |
| `ja` | 🔵 LOW | `title` | Chùa Vĩnh Tràng - Đồng Tháp \| Deep Culture | ヴィンチャン寺 - ドンタップ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Vĩnh Tràng - Đồng Tháp \| Deep Culture | 빈짱 사원 - 동탑 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
