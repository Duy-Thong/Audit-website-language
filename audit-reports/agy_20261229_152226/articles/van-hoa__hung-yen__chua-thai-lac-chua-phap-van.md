# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hung-yen/chua-thai-lac-chua-phap-van`

- **Route:** `/van-hoa/hung-yen/chua-thai-lac-chua-phap-van`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hung-yen/chua-thai-lac-chua-phap-van
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hung-yen__chua-thai-lac-chua-phap-van.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hung-yen/chua-thai-lac-chua-phap-van | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `ja` | 🟠 HIGH | `blocks[6]` | Mặt bằng tổng thể của chùa được thiết kế theo kiểu "Nội công ngoại quốc" | 寺の全体配置は「内 công 外 quốc」様式で設計され | `untranslated_vi_fragment` | Trộn chữ tiếng Việt có dấu ("công", "quốc") vào giữa cụm Hán tự tiếng Nhật. | 寺の全体配置は「内工外国」様式で設計され |
| `ko` | 🟠 HIGH | `blocks[4]` | một vị thần có nguồn gốc từ vùng Dâu (Bắc Ninh) | 마을(북닌) 지역에서 유래한 구름의 여신 파프반(法雲)을 | `mistranslation` | Dịch sai địa danh "vùng Dâu" (trung tâm Phật giáo cổ ở Bắc Ninh) thành "마을" (làng). | 저우(Dâu, 박닌) 지역에서 유래한 구름의 여신 파프반(法雲)을 |
| `de` | 🟡 MEDIUM | `blocks[6]` | Trên các cốn, đố và ván bưng | Auf den cốn, đố und ván bưng | `untranslated_vi_fragment` | Giữ nguyên thuật ngữ kiến trúc tiếng Việt (cốn, đố, ván bưng) giữa câu tiếng Đức mà không dịch hoặc giải thích. | Auf den Konsolen (cốn), Querriegeln (đố) und Holzpaneelen (ván bưng) |
| `fr` | 🟡 MEDIUM | `blocks[6]` | Trên các cốn, đố và ván bưng | Sur les cốn, đố et ván bưng | `untranslated_vi_fragment` | Giữ nguyên thuật ngữ kiến trúc tiếng Việt (cốn, đố, ván bưng) giữa câu tiếng Pháp mà không dịch hoặc giải thích. | Sur les consoles (cốn), traverses (đố) et panneaux de bois (ván bưng) |
| `ko` | 🟡 MEDIUM | `blocks[6]` | Trên các cốn, đố và ván bưng | 꼰, 독, 반브엉에 | `terminology` | Chỉ phiên âm cơ học các thuật ngữ kiến trúc gỗ Việt Nam (cốn, đố, ván bưng) sang Hangul ("đố" còn bị phiên âm sai thành "독"), không dịch nghĩa. | 건축 목부재인 꼰(cốn), 도(đố), 판벽(ván bưng)에 |
| `ko` | 🟡 MEDIUM | `blocks[6]` | mang đậm hào khí Đông A | 동아(東亞)의 기상을 담아 | `terminology` | Nhầm chữ Hán "Đông A" (東阿 - chỉ nhà Trần) thành "東亞" (Đông Á). | 동아(東阿, 쩐 왕조)의 기상을 담아 |
| `de` | 🔵 LOW | `blocks[7]` | 03 tấm bia đá cổ | 03 alte Steinstele | `grammar` | Sai số ít/số nhiều tiếng Đức: với số lượng 03 phải dùng số nhiều "Steinstelen" thay vì "Steinstele". | 3 alte Steinstelen |
