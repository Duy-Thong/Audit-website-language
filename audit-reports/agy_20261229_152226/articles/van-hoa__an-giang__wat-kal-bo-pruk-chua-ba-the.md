# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the`

- **Route:** `/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__wat-kal-bo-pruk-chua-ba-the.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟡 MEDIUM | 4 | 0 | 3 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/wat-kal-bo-pruk-chua-ba-the | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[7]` | chỉ là một công trình đơn sơ với mái lá và vách tranh | nur ein einfaches Bauwerk mit Blätterdach und Wänden aus bemalter Leinwand | `mistranslated` | Dịch nhầm 'vách tranh' (cỏ tranh) thành tường bằng vải vẽ tranh. | mit Blätterdach und Stroh-/Bambuswänden |
| `en` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa | Pháp Hoa Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa' \| Thực tế='Pháp Hoa Pagoda' \| Chuẩn H1='Phap Hoa Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `fr` | 🟡 MEDIUM | `blocks[7]` | chỉ là một công trình đơn sơ với mái lá và vách tranh | un édifice simple avec un toit de chaume et des cloisons en toile | `mistranslated` | Dịch nhầm 'vách tranh' thành 'cloisons en toile' (vách vải). | un toit de chaume et des cloisons en torchis ou en bambou |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa | Pháp Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa' \| Thực tế='Pháp Hoa寺' \| Chuẩn H1='ファップホア寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa | Pháp Hoa 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa' \| Thực tế='Pháp Hoa 사찰' \| Chuẩn H1='파프화 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Chùa Pháp Hoa | Pháp Hoa寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Pháp Hoa' \| Thực tế='Pháp Hoa寺' \| Chuẩn H1='法华寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Wat Kal Bo Pruk (Chùa Ba Thê) - An Giang \| Deep Culture | ワット・カル・ボ・プルック（バ・テー寺） - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Wat Kal Bo Pruk (Chùa Ba Thê) - An Giang \| Deep Culture | 왓 깔 보 프륵 (바 테 사원) - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
