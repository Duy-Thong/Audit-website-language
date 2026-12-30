# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/den-tho-vua-le-thai-tong`

- **Route:** `/van-hoa/son-la/den-tho-vua-le-thai-tong`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/den-tho-vua-le-thai-tong
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__den-tho-vua-le-thai-tong.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/den-tho-vua-le-thai-tong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/den-tho-vua-le-thai-tong | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/den-tho-vua-le-thai-tong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/den-tho-vua-le-thai-tong | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/den-tho-vua-le-thai-tong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/den-tho-vua-le-thai-tong | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/den-tho-vua-le-thai-tong | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[8]` | bắt được Đạo Mông cùng vợ con | モン道とその妻子...を捕らえ | `mistranslation` | Person's name 'Đạo Mông' mistranslated as a geographic circuit 'モン道' (Mong Province/Circuit). | ダオ・モンとその妻子...を捕らえ |
| `ja` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà tù Sơn La | Nhà tù Sơn La | `untranslated` | Nearby place name left untranslated in Vietnamese. | ソンラ刑務所 |
| `ja` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Sơn La | Sơn La博物館 | `mixed_script` | Vietnamese diacritics mixed with CJK characters in nearby places. | ソンラ博物館 |
| `ko` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà tù Sơn La | Nhà tù Sơn La | `untranslated` | Nearby place name left untranslated in Vietnamese. | 선라 감옥 |
| `ko` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Sơn La | Sơn La 박물관 | `mixed_script` | Vietnamese diacritics mixed with Hangul in nearby places. | 선라 박물관 |
| `zh` | 🟡 MEDIUM | `headings[8], blocks[15]` | Nhà tù Sơn La | Nhà tù Sơn La | `untranslated` | Nearby place name left untranslated in Vietnamese. | 山罗监狱 |
| `zh` | 🟡 MEDIUM | `headings[9], blocks[16]` | Bảo tàng Sơn La | Sơn La博物馆 | `mixed_script` | Vietnamese diacritics mixed with CJK characters in nearby places. | 山罗博物馆 |
| `de` | 🔵 LOW | `headings[8..9], blocks[15..16]` | Nhà tù Sơn La / Bảo tàng Sơn La | Nhà tù Sơn La / Bảo tàng Sơn La | `untranslated` | Nearby place names left untranslated in Vietnamese. | Gefängnis Sơn La / Museum Sơn La |
| `en` | 🔵 LOW | `headings[8], blocks[15]` | Nhà tù Sơn La | Nhà tù Sơn La | `untranslated` | Nearby place name left untranslated in Vietnamese. | Son La Prison |
| `es` | 🔵 LOW | `headings[8..9], blocks[15..16]` | Nhà tù Sơn La / Bảo tàng Sơn La | Nhà tù Sơn La / Bảo tàng Sơn La | `untranslated` | Nearby place names left untranslated in Vietnamese. | Prisión de Son La / Museo de Son La |
| `fr` | 🔵 LOW | `headings[8..9], blocks[15..16]` | Nhà tù Sơn La / Bảo tàng Sơn La | Nhà tù Sơn La / Bảo tàng Sơn La | `untranslated` | Nearby place names left untranslated in Vietnamese. | Prison de Sơn La / Musée de Sơn La |
