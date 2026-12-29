# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/thien-vien-truc-lam-an-giang`

- **Route:** `/van-hoa/an-giang/thien-vien-truc-lam-an-giang`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/thien-vien-truc-lam-an-giang
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__thien-vien-truc-lam-an-giang.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟡 MEDIUM | 7 | 0 | 6 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟠 HIGH | 5 | 1 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/thien-vien-truc-lam-an-giang | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `description` | bên lòng hồ Núi Sập thơ mộng | 禅院坐落于诗意的诺山湖畔 | `mistranslated` | Dịch sai địa danh Núi Sập thành 诺山. | 禅院坐落于诗意的努伊萨普山（Núi Sập）湖畔 |
| `en` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Quang' \| Thực tế='Phật Quang Pagoda' \| Chuẩn H1='Phat Quang Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `en` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo Pagoda | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo Pagoda' \| Chuẩn H1='Huynh Dao Pagoda' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `es` | 🟡 MEDIUM | `blocks[10]` | không gian thiền môn lắng đọng | un espacio de puerta zen sereno | `cultural_term_error` | Dịch máy 'thiền môn' thành 'puerta zen' (cánh cửa thiền). | un espacio monástico zen sereno |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Quang' \| Thực tế='Phật Quang寺' \| Chuẩn H1='仏光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo寺' \| Chuẩn H1='フイン・ダオ寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Chùa Serey Meang Kolsakor | Serey Meang Kolsakor寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Serey Meang Kolsakor' \| Thực tế='Serey Meang Kolsakor寺' \| Chuẩn H1='セレイ・ミエン・コルサコル寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Quang' \| Thực tế='Phật Quang 사찰' \| Chuẩn H1='팟꽝 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo 사찰 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo 사찰' \| Chuẩn H1='후인다오 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Chùa Serey Meang Kolsakor | Serey Meang Kolsakor 사찰 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Serey Meang Kolsakor' \| Thực tế='Serey Meang Kolsakor 사찰' \| Chuẩn H1='세레이 메앙 콜사코르 사원' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `description` | bên lòng hồ Núi Sập thơ mộng | 그림처럼 아름다운 눼이삽 호수 바로 옆에 | `mistranslated` | Lỗi chính tả phiên âm Núi Sập thành '눼이삽'. | 그림처럼 아름다운 누이삽 호수 바로 옆에 |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Phật) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Chùa Phật Quang | Phật Quang寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Phật Quang' \| Thực tế='Phật Quang寺' \| Chuẩn H1='佛光寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đạo寺) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Chùa Huỳnh Đạo | Huỳnh Đạo寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Huỳnh Đạo' \| Thực tế='Huỳnh Đạo寺' \| Chuẩn H1='黄道寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🔵 LOW | `title` | Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture | ティエン・ヴィエン・チュック・ラム・アンザン - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Thiền Viện Trúc Lâm An Giang - An Giang \| Deep Culture | 티엔비엔 쭉럼 안장 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
