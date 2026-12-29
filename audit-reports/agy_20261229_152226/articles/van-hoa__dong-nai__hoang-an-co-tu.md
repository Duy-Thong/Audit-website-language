# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/hoang-an-co-tu`

- **Route:** `/van-hoa/dong-nai/hoang-an-co-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/hoang-an-co-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__hoang-an-co-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/hoang-an-co-tu | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/hoang-an-co-tu | 🟠 HIGH | 3 | 1 | 0 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/hoang-an-co-tu | 🟠 HIGH | 3 | 1 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/hoang-an-co-tu | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/hoang-an-co-tu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/hoang-an-co-tu | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/hoang-an-co-tu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟠 HIGH | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `untranslated_word` | Sót động từ tiếng Việt "thờ" trong tên địa điểm tiếng Anh do tách dịch sai từ "Đền thờ". | Nguyen Huu Canh Temple |
| `ja` | 🟠 HIGH | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `untranslated_word` | Sót động từ tiếng Việt "thờ" và trộn Latin có dấu với chữ Hán "祠". | グエン・フー・カイン廟 |
| `ko` | 🟠 HIGH | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `untranslated_word` | Sót động từ tiếng Việt "thờ" và trộn Latin có dấu với chữ Hangul "사당". | 응우옌 흐우 까인 사당 |
| `zh` | 🟠 HIGH | `headings[9]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `untranslated_word` | Sót động từ tiếng Việt "thờ" và trộn Latin có dấu với chữ Hán "庙". | 阮有镜祠 |
| `de` | 🟡 MEDIUM | `headings[4], blocks[5], blocks[10], blocks[11]` | cây dầu rái cổ thụ | ihren alten dầu rái-Baum | `untranslated_word` | Sót danh từ tiếng Việt "dầu rái" (và "dầu") giữa câu tiếng Đức. | ihren alten Dipterocarpus-Baum |
| `es` | 🟡 MEDIUM | `blocks[19]` | Chùa Thanh Lương | Pagoda Thanh Lương | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Thanh Lương' \| Thực tế='Pagoda Thanh Lương' \| Chuẩn H1='Pagoda Thanh Luong' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `headings[4], blocks[5], blocks[10], blocks[11]` | cây dầu rái cổ thụ | un antiguo árbol de dầu gigante | `untranslated_word` | Sót từ tiếng Việt "dầu" giữa câu tiếng Tây Ban Nha. | un antiguo árbol dipterocarpo |
| `fr` | 🟡 MEDIUM | `headings[4], blocks[5], blocks[10], blocks[11]` | cây dầu rái cổ thụ | son arbre dầu rái centenaire | `untranslated_word` | Sót danh từ tiếng Việt "dầu rái" (và "dầu") giữa câu tiếng Pháp. | son diptérocarpe centenaire |
| `de` | 🔵 LOW | `blocks[7]` | mắc bệnh phong nặng | an einer schweren Hautkrankheit litt | `mistranslation` | Dịch chưa chính xác: "bệnh phong" (Lepra) bị dịch chung chung thành "Hautkrankheit" (bệnh ngoài da). | an einer schweren Lepra-Erkrankung litt |
| `fr` | 🔵 LOW | `blocks[7]` | mắc bệnh phong nặng | souffrant d'une grave maladie de peau | `mistranslation` | Dịch chưa chính xác: "bệnh phong" (lèpre) bị dịch chung chung thành "maladie de peau" (bệnh ngoài da). | souffrant d'une forme grave de lèpre |
| `ja` | 🔵 LOW | `headings[7], headings[8]` | Chùa Đại Giác / Chùa Ông - Thất Phủ Cổ Miếu | Đại Giác寺 / Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | ダイギアック寺 / オング寺 - 七府古廟 |
| `ja` | 🔵 LOW | `title` | Hoàng Ân Cổ Tự - Đồng Nai \| Deep Culture | ホアン・アン古寺 - ドンナイ省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `headings[7], headings[8]` | Chùa Đại Giác / Chùa Ông - Thất Phủ Cổ Miếu | Đại Giác 사찰 / Ông - Thất Phủ Cổ Miếu 사찰 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hangul (사찰) trong mục địa điểm gần đây. | 다이각 사원 / 오공사 - 칠부고묘 |
| `ko` | 🔵 LOW | `title` | Hoàng Ân Cổ Tự - Đồng Nai \| Deep Culture | 황언고사 - 동나이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `headings[7], headings[8]` | Chùa Đại Giác / Chùa Ông - Thất Phủ Cổ Miếu | Đại Giác寺 / Ông - Thất Phủ Cổ Miếu寺 | `mixed_script` | Trộn ký tự Latin có dấu tiếng Việt với chữ Hán (寺) trong mục địa điểm gần đây. | 大觉寺 / 翁寺 - 七府古庙 |
