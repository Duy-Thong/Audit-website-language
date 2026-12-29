# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi`

- **Route:** `/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ho-chi-minh__khu-di-tich-lich-su-dia-dao-cu-chi.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🔵 LOW | 1 | 0 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ho-chi-minh/khu-di-tich-lich-su-dia-dao-cu-chi | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `headings[13], blocks[20]` | Chùa Thiền Lâm (Chùa Gò Kén) | 禅林寺（高棉丘寺） | `proper_name` | Dịch sai địa danh 'Gò Kén' thành '高棉丘' (đồi Cao Miên/Khmer). | 禅林寺（Gò Kén寺） |
| `en` | 🟡 MEDIUM | `blocks[14]` | Đền Tưởng niệm Liệt sĩ Bến Dược | Tưởng niệm Liệt sĩ Bến Dược Temple | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Đền Tưởng niệm Liệt sĩ Bến Dược' \| Thực tế='Tưởng niệm Liệt sĩ Bến Dược Temple' \| Chuẩn H1='Ben Duoc Martyrs Memorial Temple' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[10]` | làm bánh tráng tại Bến Dược | hacer panqueques de arroz en Ben Duoc | `mistranslation` | Dịch sai 'bánh tráng' (rice paper) thành 'panqueques de arroz' (bánh kếp/bánh xèo). | hacer papel de arroz en Ben Duoc |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Tu viện Khánh An | Tu viện Khánh An | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (viện) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Tưởng niệm Liệt sĩ Bến Dược | Tưởng niệm Liệt sĩ Bến Dược祠 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán (CJK). | ベンドゥオック烈士記念祠 |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Tu viện Khánh An | Tu viện Khánh An | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (viện) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Tưởng niệm Liệt sĩ Bến Dược | Tưởng niệm Liệt sĩ Bến Dược 사당 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul. | 벤즈억 전몰자 추모 사당 |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Tu viện Khánh An | Tu viện Khánh An | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (viện) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[7], blocks[14]` | Đền Tưởng niệm Liệt sĩ Bến Dược | Tưởng niệm Liệt sĩ Bến Dược庙 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán. | 槟药烈士纪念祠 |
| `de` | 🔵 LOW | `blocks[11]` | Di tích quốc gia đặc biệt | nationales Sondendenkmal | `grammar_typo` | Lỗi chính tả tiếng Đức ('Sondendenkmal' thay vì 'Sonderdenkmal'). | nationales Sonderdenkmal |
| `es` | 🔵 LOW | `blocks[10]` | và hình dung cuộc sống | y imaginar la vida | `grammar` | Sai ngữ pháp tiếng Tây Ban Nha: trước từ bắt đầu bằng 'i-', liên từ 'y' phải đổi thành 'e'. | e imaginar la vida |
| `ko` | 🔵 LOW | `title` | Khu di tích lịch sử Địa đạo Củ Chi - Hồ Chí Minh \| Deep Culture | 꾸찌 터널 역사 유적지 - 호치민시 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
