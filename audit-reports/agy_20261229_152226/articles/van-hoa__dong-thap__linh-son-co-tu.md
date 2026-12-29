# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-thap/linh-son-co-tu`

- **Route:** `/van-hoa/dong-thap/linh-son-co-tu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-thap/linh-son-co-tu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-thap__linh-son-co-tu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-thap/linh-son-co-tu | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-thap/linh-son-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-thap/linh-son-co-tu | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-thap/linh-son-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-thap/linh-son-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-thap/linh-son-co-tu | 🔵 LOW | 2 | 0 | 0 | 2 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-thap/linh-son-co-tu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `ko` | 🟠 HIGH | `blocks[11]` | Linh Sơn Cổ Tự còn gắn với Hòa thượng Thích Bửu Đạt... lễ tưởng niệm Hòa thượng Thích Bửu Đạt | 린선 고사는 또한... 팜 부우 닷 스님과도 연결되어 있습니다... 팜 부우 닷 스님을 추모하는 법회를 | `wrong_name` | Monastic name 'Thích Bửu Đạt' is mistranslated twice as '팜 부우 닷' (Phạm Bửu Đạt), changing 'Thích' to 'Phạm'. **→ Gợi ý:** Replace '팜 부우 닷 스님' with '틱 부우 닷 스님'. |
| `ko` | 🟡 MEDIUM | `description` | từng in dấu chân hoạt động của Cụ Phó... | 응우옌 신 삭 부방(부방 출신 응우옌 신 삭)의 활동 흔적과 | `mistranslation` | '부방 출신' means 'from/born in Phó bảng', mistaking the imperial exam title 'Phó bảng' for a hometown. **→ Gợi ý:** Remove '(부방 출신 응우옌 신 삭)' or explain as '(과거 시험 급제 칭호)'. |
| `de` | 🔵 LOW | `blocks[10]` | hoạt động dạy học của cụ tại Nam Bộ. | seiner Lehrtätigkeit in Nam Bộ verbunden sind. | `untranslated_term` | 'Nam Bộ' is left untranslated in German instead of 'Südvietnam'. **→ Gợi ý:** Replace 'Nam Bộ' with 'Südvietnam'. |
| `de` | 🔵 LOW | `blocks[6]` | gắn chặt với lịch sử Linh Sơn Cổ Tự | eng mit der Geschichte von Alte Pagode Linh Sơn verbunden ist | `grammar` | Uninflected 'von Alte Pagode' (also in blocks[9], blocks[11]) instead of proper German case/article. **→ Gợi ý:** Use 'der Alten Pagode Linh Sơn' / 'Die Alte Pagode Linh Sơn'. |
| `en` | 🔵 LOW | `blocks[10]` | gắn với hoạt động dạy học của cụ tại Nam Bộ. | associated with his teaching activities in Nam Bộ. | `untranslated_term` | 'Nam Bộ' is left untranslated in English instead of 'Southern Vietnam'. **→ Gợi ý:** Replace 'Nam Bộ' with 'Southern Vietnam'. |
