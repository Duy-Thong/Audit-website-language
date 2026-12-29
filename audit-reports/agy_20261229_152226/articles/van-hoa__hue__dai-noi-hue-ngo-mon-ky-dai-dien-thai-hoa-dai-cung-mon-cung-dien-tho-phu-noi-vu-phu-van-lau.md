# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau`

- **Route:** `/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hue__dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hue/dai-noi-hue-ngo-mon-ky-dai-dien-thai-hoa-dai-cung-mon-cung-dien-tho-phu-noi-vu-phu-van-lau | 🔵 LOW | 1 | 0 | 0 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `fr` | 🟠 HIGH | `blocks[5]` | Đại Nội gồm hai lớp không gian chính là Hoàng Thành và Tử Cấm Thành. | La Cité impériale comprend deux espaces principaux : la Cité pourpre impériale et la Cité pourpre interdite. | `mistranslation` | 'Hoàng Thành' (Cité impériale) bị dịch nhầm thành 'Cité pourpre impériale' (nhầm Hoàng = vàng/vua với Tử = tím) ở description và blocks[5,6,7,8,9,13]. | Dùng 'la Cité impériale' cho Hoàng Thành và 'la Citadelle impériale / Đại Nội' cho Đại Nội. |
| `en` | 🟡 MEDIUM | `blocks[12]` | nhiều công trình tiêu biểu khác như Ngọ Môn, Điện Thái Hòa, Thế Miếu, Cung Diên Thọ | many other typical structures such as the Meridian Gate, Thai Hoa Palace, The Temple, Dien Tho Palace | `wrong_proper_noun` | Tên di tích 'Thế Miếu' bị dịch thành 'The Temple', dễ gây hiểu nhầm là mạo từ 'The' + 'Temple'. | The Mieu Temple (hoặc The To Temple) |
| `en` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình Museum | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trong tiêu đề tiếng Anh (lặp lại ở blocks[16]). | Museum of Royal Antiquities |
| `ja` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物館 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trước '博物館' (lặp lại ở blocks[16]). | 宮廷古物博物館 |
| `ko` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình 박물관 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trong tiêu đề tiếng Hàn (lặp lại ở blocks[16]). | 황실 고물 박물관 |
| `zh` | 🟡 MEDIUM | `headings[4]` | Bảo tàng Cổ vật Cung đình | Cổ vật Cung đình博物馆 | `untranslated_fragment` | Cụm từ tiếng Việt 'Cổ vật Cung đình' bị sót nguyên dạng trước '博物馆' (lặp lại ở blocks[16]). | 宫廷古物博物馆 |
| `es` | 🔵 LOW | `blocks[8]` | mái ngói hoàng lưu ly | los tejados de tejas hoàng lưu ly | `untranslated_fragment` | Thuật ngữ tiếng Việt 'hoàng lưu ly' (cũng như 'pháp lam' ở blocks[11] và 'hoàng lưu ly' ở blocks[15]) bị để nguyên giữa câu tiếng Tây Ban Nha. | los tejados de tejas vidriadas amarillas (hoàng lưu ly) |
