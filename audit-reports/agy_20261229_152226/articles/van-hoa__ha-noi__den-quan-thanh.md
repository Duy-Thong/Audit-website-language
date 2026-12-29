# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/den-quan-thanh`

- **Route:** `/van-hoa/ha-noi/den-quan-thanh`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/den-quan-thanh
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__den-quan-thanh.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/den-quan-thanh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/den-quan-thanh | 🟡 MEDIUM | 6 | 0 | 5 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/den-quan-thanh | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/den-quan-thanh | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[4]` | Đền Quán Thánh (Trấn Vũ Quán) là một trong Thăng Long Tứ Trấn | クアンタイン寺（チャンバオ観）はタンロン四鎮の一つであり | `mistranslation` | Sai tên gọi lịch sử: 'Trấn Vũ Quán' bị phiên âm nhầm thành 'チャンバオ観' (Trấn Bảo Quán). | クアンタイン寺（チャンヴー観）はタンロン四鎮の一つであり |
| `zh` | 🟠 HIGH | `blocks[4]` | bên cửa ngõ phía nam Hồ Tây. | 西湖东南门户旁。 | `factual_error` | Dịch sai phương hướng địa lý: 'phía nam' (南) bị dịch thành '东南' (đông nam). | 西湖南门户旁。 |
| `ja` | 🟡 MEDIUM | `blocks[10]` | Hoàng thành Thăng Long | タンロン遺跡 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Hoàng thành Thăng Long' \| Thực tế='タンロン遺跡' \| Chuẩn H1='タンロン皇城' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ja` | 🟡 MEDIUM | `blocks[11]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | Chùa Một Cột | 일주사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='일주사' \| Chuẩn H1='못탑사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | Đền Quán Thánh (Trấn Vũ Quán) là một trong Thăng Long Tứ Trấn, giữ vai trò trấn giữ phía Bắc kinh thành Thăng Long. Đền | 꽌타인 사원(쩐부꽌)은 탕롱 사진(昇龍四鎭) 중 하나로, 탕롱 왕성의 북쪽을 수호하는 역할을 담당했다. 이 사원은 리 태조 치세인 1010년, 탕롱으로 천도한 직후에 건립되어 현천진무(玄天鎭武)를 모셨다. 현천진무는 | `hanzi_in_ko` | Lẫn chữ Hán (四天昇武玄鎭龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (四天昇武玄鎭龍) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Trải qua hơn một nghìn năm, Đền Quán Thánh nhiều lần được trùng tu nhưng vẫn bảo tồn được bố cục kiến trúc truyền thống | 천 년 이상의 세월 동안 꽌타인 사원은 여러 차례 중수되었지만, 전통적인 건축 배치와 많은 귀중한 유물을 여전히 보존하고 있다. 이 건축물은 삼관문, 사원 마당, 전제(前祭)와 후궁(後宮)으로 구성되어 있으며, 신도 | `hanzi_in_ko` | Lẫn chữ Hán (前宮後神祭道) trong văn bản tiếng Hàn. | Chuyển chữ Hán (前宮後神祭道) sang Hangul tương ứng. |
| `ko` | 🟡 MEDIUM | `blocks[7]` | Cùng với Đền Bạch Mã, Đền Voi Phục và Đền Kim Liên, Đền Quán Thánh tạo thành hệ thống Thăng Long Tứ Trấn, phản ánh tư du | 바익마 사원, 보이푹 사원, 낌리엔 사원과 함께 꽌타인 사원은 탕롱 사진(昇龍四鎭) 체계를 이루며, 봉건 시대 베트남인의 도시 계획 사고와 왕성 수호 신앙을 반영하고 있다. 2022년, 탕롱 사진은 정부 총리에 의해 | `hanzi_in_ko` | Lẫn chữ Hán (四昇鎭龍) trong văn bản tiếng Hàn. | Chuyển chữ Hán (四昇鎭龍) sang Hangul tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Chùa Một Cột | 一柱寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='一柱寺' \| Chuẩn H1='独柱寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🔵 LOW | `title` | Đền Quán Thánh - Hà Nội \| Deep Culture | 꽌타인 사원 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
