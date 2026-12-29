# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/an-giang/chua-phap-hoa`

- **Route:** `/van-hoa/an-giang/chua-phap-hoa`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/an-giang/chua-phap-hoa
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__an-giang__chua-phap-hoa.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 4 | 0 | 4 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/an-giang/chua-phap-hoa | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/an-giang/chua-phap-hoa | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[9]` | phía sau điểm xuyết phù điêu tòa sen | dahinter schmücken ein Lotusteppich-Relief | `mistranslated` | Dịch nhầm 'tòa sen' thành 'thảm sen' (Lotusteppich). | ein Lotusthron-Relief |
| `en` | 🟡 MEDIUM | `blocks[14]` | Wat Kal Bo Pruk (Chùa Ba Thê) | Wat Kal Bo Pruk (Chua Ba The) | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Wat Kal Bo Pruk (Chùa Ba Thê)' \| Thực tế='Wat Kal Bo Pruk (Chua Ba The)' \| Chuẩn H1='Wat Kal Bo Pruk (Ba The Pagoda)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[14]` | Wat Kal Bo Pruk (Chùa Ba Thê) | Wat Kal Bo Pruk | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Wat Kal Bo Pruk (Chùa Ba Thê)' \| Thực tế='Wat Kal Bo Pruk' \| Chuẩn H1='ワット・カル・ボ・プルック（バ・テー寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[5]` | nay là phường Long Xuyên, tỉnh An Giang | ファップホア寺はアンヤン省ロンスエン坊（旧ドンスエン坊） | `mistranslated` | Phiên âm sai tên tỉnh An Giang thành 'アンヤン省'. | アンザン省ロンスエン坊 |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[14]` | Wat Kal Bo Pruk (Chùa Ba Thê) | Wat Kal Bo Pruk | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Wat Kal Bo Pruk (Chùa Ba Thê)' \| Thực tế='Wat Kal Bo Pruk' \| Chuẩn H1='왓 깔 보 프륵 (바 테 사원)' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | phường Đông Xuyên, thành phố Long Xuyên | 안장성 롱쑤옌시(구 동쑤옌坊) | `unnatural_phrasing` | Lẫn chữ Hán '坊' vào văn bản tiếng Hàn. | (구 동쑤옌 방) |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Chùa Pháp Hoa được gầy dựng và gìn giữ qua nhiều thế hệ chư Ni. Công trình từng gắn liền với sự coi sóc của Ni trưởng Th | 파프화 사원은 여러 세대의 비구니들을 통해 세워지고 지켜져 왔습니다. 이 건물은 비구니 스님 틱 니 느 응옥(Thích nữ Như Ngọc)의 관리와 관련이 있으며, 현재는 비구니 스님 틱 니 느 딘(Thích n | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (nữ, Như, Ngọc)의, nữ, Như, Định)이) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Tịnh Xá Bửu Viên | Tịnh Xá Bửu Viên | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Bửu) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[14]` | Wat Kal Bo Pruk (Chùa Ba Thê) | Wat Kal Bo Pruk | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Wat Kal Bo Pruk (Chùa Ba Thê)' \| Thực tế='Wat Kal Bo Pruk' \| Chuẩn H1='瓦卡尔博普鲁寺（巴瑟寺）' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[15]` | Tịnh Xá Ngọc Giang | Tịnh Xá Ngọc Giang | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Tịnh, Ngọc) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[7]` | Chùa Pháp Hoa được gầy dựng và gìn giữ qua nhiều thế hệ chư Ni. Công trình từng gắn liền với sự coi sóc của Ni trưởng Th | 法华寺由历代尼众创建并守护。该建筑曾与释女如玉尼长（Ni trưởng Thích nữ Như Ngọc）的看护密切相关，目前由释女如定尼长（Ni trưởng Thích nữ Như Định）担任住持。除了维持修学课程外，寺庙还积极 | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (trưởng, nữ, Như, Ngọc）的看护密切相关，目前由释女如定尼长（Ni, trưởng, nữ, Như, Định）担任住持。除了维持修学课程外，寺庙还积极参与当地的社会慈善活动。为了满足日益增长的宗教活动需求，2025年初，寺院举行了大规模重修奠基仪式，扩建供奉空间和住宿场所。) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `ja` | 🔵 LOW | `title` | Chùa Pháp Hoa - An Giang \| Deep Culture | ファップホア寺 - アンザン省 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
| `ko` | 🔵 LOW | `title` | Chùa Pháp Hoa - An Giang \| Deep Culture | 파프화 사원 - 안장 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
