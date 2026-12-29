# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dien-bien/ban-men`

- **Route:** `/van-hoa/dien-bien/ban-men`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dien-bien/ban-men
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dien-bien__ban-men.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 6 | 0 | 4 | 2 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dien-bien/ban-men | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dien-bien/ban-men | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi Village | `partial_translation` | Chỉ dịch 'Bản' thành 'Village', để sót cụm từ tiếng Việt 'Văn hóa Du lịch' chưa dịch. | Phieng Loi Cultural Tourism Village |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[18]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='リン・クアン寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[19]` | Đồi Him Lam | Đồi Him Lam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `partial_translation` | Chỉ dịch 'Bản' thành '村', để sót cụm tiếng Việt có dấu 'Văn hóa Du lịch' lẫn chữ Hán. | ピエンロイ文化観光村 |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[18]` | Chùa Linh Quang | Linh Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang 사찰' \| Chuẩn H1='린광 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[19]` | Đồi Him Lam | Đồi Him Lam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi 마을 | `partial_translation` | Chỉ dịch 'Bản' thành '마을', để sót cụm tiếng Việt 'Văn hóa Du lịch' chưa dịch. | 피엥러이 문화관광마을 |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Quan niệm về “An cư lạc nghiệp” | Quan niệm về “An cư lạc nghiệp” | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (niệm, về, cư, lạc, nghiệp) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[18]` | Chùa Linh Quang | Linh Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Linh Quang' \| Thực tế='Linh Quang寺' \| Chuẩn H1='灵光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[19]` | Đồi Him Lam | Đồi Him Lam | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đồi) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `headings[13], blocks[18]` | Bản Văn hóa Du lịch Phiêng Lơi | Văn hóa Du lịch Phiêng Lơi村 | `partial_translation` | Chỉ dịch 'Bản' thành '村', để sót cụm tiếng Việt có dấu 'Văn hóa Du lịch' lẫn chữ Hán. | 扁莱文化旅游村 |
| `zh` | 🟡 MEDIUM | `headings[3], blocks[7]` | nghệ thuật Xòe Thái / múa xòe Thái | 泰族扇舞艺术 / 泰族扇舞 | `cultural_term` | Dịch sai thuật ngữ văn hóa: Xòe Thái là múa vòng tròn (圈舞), không phải múa quạt (扇舞). | 泰族圈舞艺术 / 泰族圈舞 |
| `ja` | 🔵 LOW | `blocks[7]` | tại Bản Mển | バン・・メンにおける | `typo` | Lỗi đánh máy lặp hai dấu chấm giữa 'バン・・メン'. | バン・メンにおける |
| `ja` | 🔵 LOW | `title` | Bản Mển - Điện Biên \| Deep Culture | バン・メン - ディエンビエン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Bản Mển - Điện Biên \| Deep Culture | 반 멘 - 디엔비엔 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `zh` | 🔵 LOW | `blocks[10]` | thịt trâu gác bếp | 腊肉 | `mistranslation` | '腊肉' chỉ thịt xông khói nói chung (thường là thịt lợn), làm mất nghĩa đặc sản 'thịt trâu gác bếp'. | 烟熏水牛肉干 |
