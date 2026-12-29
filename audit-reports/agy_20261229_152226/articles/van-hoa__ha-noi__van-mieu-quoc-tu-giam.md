# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ha-noi/van-mieu-quoc-tu-giam`

- **Route:** `/van-hoa/ha-noi/van-mieu-quoc-tu-giam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ha-noi/van-mieu-quoc-tu-giam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ha-noi__van-mieu-quoc-tu-giam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟡 MEDIUM | 5 | 0 | 4 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟠 HIGH | 2 | 1 | 0 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ha-noi/van-mieu-quoc-tu-giam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks[6]` | vừa có giá trị lịch sử, vừa phản ánh tư tưởng trọng dụng nhân tài | und haben sowohl historischen Wert als auch die Wertschätzung von Talenten ... wider. | `grammar_omission` | Thiếu động từ 'spiegeln' đi cùng tiền tố tách 'wider' ('spiegeln ... wider'), khiến câu sai ngữ pháp và mất nghĩa 'phản ánh'. | Sửa thành '...als auch spiegeln sie die Wertschätzung von Talenten ... wider.' |
| `ja` | 🟡 MEDIUM | `blocks[12]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ja` | 🟡 MEDIUM | `blocks[13]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ja cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[11]` | Chùa Một Cột | 일주사 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='일주사' \| Chuẩn H1='못탑사' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `ko` | 🟡 MEDIUM | `blocks[12]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[13]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang ko cho đồng bộ. |
| `ko` | 🟡 MEDIUM | `blocks[4]` | phường Văn Miếu – Quốc Tử Giám, thành phố Hà Nội | 하노이시 반미에우-꾸옥뜨지암坊에 위치해 있습니다. | `mixed_script` | Trộn ký tự Hán tự '坊' trực tiếp vào giữa câu tiếng Hàn (Hangul). | Thay '반미에우-꾸옥뜨지암坊' bằng '반미에우-꾸옥뜨지암방' hoặc '반미에우-꾸옥뜨지암동'. |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Chùa Một Cột | 一柱寺 | `glossary_mismatch` | Tên địa danh/di tích không khớp chuẩn H1: VI='Chùa Một Cột' \| Thực tế='一柱寺' \| Chuẩn H1='独柱寺' | Đồng bộ tên gọi theo đúng chuẩn H1 của bài đích. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | QT Ba Đình - Phủ Chủ Tịch - Lăng Bác | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Đình, Phủ, Chủ, Tịch, Lăng) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `zh` | 🟡 MEDIUM | `blocks[13]` | Nhà tù Hỏa Lò | Nhà tù Hỏa Lò | `vi_diacritic_in_cjk` | Từ/cụm tiếng Việt có dấu (Hỏa) bị giữ nguyên trong bản CJK. | Dịch hoặc phiên âm sang zh cho đồng bộ. |
| `de` | 🔵 LOW | `blocks[4]` | quần thể di tích lịch sử, văn hóa và giáo dục | ist ein ensemble historischer, kultureller und bildungsbezogener Denkmäler | `grammar_orthography` | Danh từ 'Ensemble' trong tiếng Đức không viết hoa chữ cái đầu. | Viết hoa thành 'Ensemble'. |
| `ko` | 🔵 LOW | `title` | Văn miếu Quốc Tử Giám - Hà Nội \| Deep Culture | 문묘 국자감 - 하노이 \| Deep Culture | `nfd_unicode` | Chuỗi sử dụng Unicode tổ hợp NFD (chưa chuẩn hóa NFC). | Chuẩn hóa chuỗi sang Unicode NFC. |
